# 全尺度平方泡图比较中的荷二比下降

**研究稿，待复核。** 本页接续[原题与部分证明](proof.md)，汇总自由态普通平方泡图路线，并证明一个可从任意内尺度启动的估计。工作在 $\mathbb Z^3$ 的零外场最近邻铁磁 XY，边权 $\exp(\beta\cos(\theta_x-\theta_y))$，先取自由盒穷竭，固定 $\beta=\beta_\chi$。令 $z_x=e^{\mathrm i\theta_x}$，$Q_R=\{|x|_\infty\le R\}$，
$$
 G(x)=\langle z_0\bar z_x\rangle,\quad K(x)=\langle z_0^2\bar z_x^2\rangle,\quad
 X_R=\sum_{Q_R}G,\quad \mathcal B_R=\sum_{Q_R}G^2,\quad
 \mathcal K_R=\sum_{Q_R}K,\qquad D_R=X_R^2/R^3 .
$$
设 $P(x)$ 为[无穷单端普通链](inversevisit.md)访问 $x$ 的概率，$\mathcal P_R=\sum_{Q_R}P(x)^2$。这个量是两条独立普通单端链的平均交点数。先固定读数范围和端点作自由极限，再送端点至无穷。

## 一个由二点读出的逐尺度限制

固定 $0<\eta<1/2$，置
$$
 A_i=2^{-3i/2}X_{2^i},\quad v_i=2^{3i/2}\sqrt{K(2^i e_1)},\quad
 L_i=\max_{0\le j\le i} 2^{-\eta(i-j)} A_j,\quad
 V_i=\max_{0\le j\le i} 2^{-\eta(i-j)} v_j,\qquad
 Q_i^*=\frac{V_i}{L_i}.
$$
分别对两种荷取内层最大值，指标零对应格距一。下述量只依赖这两种全格二点。对任意 $0<p<3$，
$$
 \boxed{\qquad
       \sum_{i=0}^n (Q_i^*)^{-p/4}
           = o\left(\sum_{i=0}^n A_i^p\right) .
 \qquad}                                                            \tag{1}
$$
特别地对 $p=2$ 有
$$
 \boxed{\quad
   \sum_{i=0}^n
     \left(\frac{\mathcal B_{2^i}}{\mathcal K_{2^i}}\right)^{1/4}
       =o(\mathcal B_{2^n}),\qquad
   \inf_{0\le m\le n}
     \frac{\sqrt{Q_m^*}\ \mathcal B_{2^n}}{n-m+1}
        \ \longrightarrow\infty .
 \quad}                                                             \tag{2}
$$
这两式允许小比值只在某个内半径首次出现，无须在外部另设荷二的上界。例如若沿一列 $m\to\infty$ 有 $Q_m^*\le C m^{-\delta}$，则 $\mathcal B_{2^{2m}}/m^{1+\delta/2}\to\infty$。在 $Q_m^*$ 有一致下界的另一支，$\mathcal B_R,\mathcal P_R,\mathcal K_R$ 三者可比。

### 证明

令 $a_i=2^{3i/2}G(2^i e_1)$。由[位置比较](../infrared/scale.md)与几何卷积，
$$
 a_i\lesssim A_i\le C\sum_{j=0}^i2^{-3(i-j)/2}a_j,\qquad
 \sum_{i=0}^n L_i^p\asymp\sum_{i=0}^n A_i^p\asymp\sum_{i=0}^n a_i^p .
$$
原点由 $a_0>0$ 吸收。$p<1$ 用次可加性，否则用 Jensen。取 $p=2$ 由最大范数与一范数两种分壳可知三个和都与 $\mathcal B_{2^n}$ 可比，荷二同理有 $\sum V_i^2\asymp\sum v_i^2\asymp\mathcal K_{2^n}$。由[混合泡图 (3)](mixedbubble.md)，
$$
          \sum_{i=0}^n V_i^{-p/3}=o\left(\sum_{i=0}^n A_i^p\right).
$$
对 $V_i^{-p/4}L_i^{p/4}$ 用指数 $4/3,4$ 的 Hölder 不等式即得 (1)。

由[平滑荷比 (1)](chargeratio.md)的二进形式，取其中的 $\alpha=3/2+\eta$，有
$$
                       Q_j^*\le C_\eta Q_i^* \qquad(j\ge i).         \tag{3}
$$
这一步是无条件的格点输入。特别
$$
 \mathcal K_{2^i}\asymp\sum_{j\le i}V_j^2
       \ge c_\eta (Q_i^*)^2\sum_{j\le i} L_j^2
       \gtrsim_\eta (Q_i^*)^2\mathcal B_{2^i}.
$$
故 (1) 给出 (2) 第一式。又 (1) 左侧在 $m\le i\le n$ 上至少为 $c_\eta(n-m+1)/\sqrt{Q_m^*}$，故得第二式，常数与 $m,n$ 无关。

由 (3)，$Q_i^*$ 或趋于零，或有一致正下界。第二种情形刚证 $\mathcal K_R\gtrsim\mathcal B_R$，一般 $R$ 由邻近二进半径和固定倍增得到。按[单端桥比较 (2)](ordinarybubble.md)，$K(x)\le 2G(x)P(x)$，所以 $\mathcal K_R\le 2\sqrt{\mathcal B_R\mathcal P_R}$。结合 $\mathcal P_R\lesssim\mathcal K_R\le\mathcal B_R$ 就是所称三者可比。若 $Q_i^*\to0$，则 $\sum_{i\le n}V_i^2=o(\sum_{i\le n} L_i^2)$，因为分母趋于无穷。因此两种比值 $\mathcal K_R/\mathcal B_R,\mathcal P_R/\mathcal B_R$ 同时趋零。这一支恰为 $K(x)/G(x)^2\to0$ 的情形。后一条件蕴含 $\mathcal K_R=o(\mathcal B_R)$，反之若点态比上极限为正，对[同号三角](collisionlimit.md)两条重合远腿插入任意固定 $x$，送远腿至无穷得 $2P(x)/G(x)\ge\limsup_{|y|\to\infty}K(y)/G(y)^2$，与 $\mathcal P_R=o(\mathcal B_R)$ 矛盾。

## 各个输入分别解决的问题

在 $g(r)=G(re_1)$、$Y_R=1+\sum_{j=1}^R jg(j)$ 下，所用的严格反射结论为
$$
                    Rg(R)Y_R\to\infty .
$$
当荷二比上极限为正，[双荷回避和根律重加权](rootunconditional.md)把无穷根迹与普通探针的共同点传回有限镜面，用[首停后的重复命中](stopcluster.md)给出严格增益。当荷二比趋零，[任意远腿三角](fartriangle.md)先使普通一访相对于二点积趋零。浅层须保留生存因子，具体用[吸收后的单端律](absorbedroot.md)和[首入内盒的两种次序](shallowtriangle.md)。这两支在临界点都用到了红外振幅消失。

[二进求和](strictreflection.md)给 $\mathcal B_R/\log R\to\infty$。为保留荷二因子，[访问数负矩](inversevisit.md)进一步随机移动镜面，把低访问事件的概率保留在首停上界中。经[混合下界](mixedbubble.md)和[外环局部化](annularbubble.md)，对任意固定 $0<\alpha<3/7$，令 $\Delta F=F_R-F_{\lfloor R^\alpha\rfloor}$，有
$$
          (\Delta\mathcal B)^3
           \min\{\Delta\mathcal P,\Delta\mathcal K\}
                     \big/(\log R)^4\to\infty .
$$
独立地，[有限桥比较](ordinarybubble.md)给 $\mathcal P_R\gtrsim\log(2+\mathcal B_R)$。这些结论与 (1)–(2) 均无四点反设。

## 距离非高斯性还缺哪一步

仍待证的是 $\mathcal B_R\lesssim D_R$。若此式成立，令 $S_n=\sum_{i\le n}A_i^2\asymp\mathcal B_{2^n}$。则 $A_n^2\ge c S_n$，可取 $0<c<1$，故 $S_{n-1}\le(1-c)S_n$。迭代并用固定倍率比较可得对某个 $\epsilon>0$，
$$
                  X_r/X_R\le C(r/R)^{3/2+\epsilon}
                           \qquad(1\le r\le R).
$$
反向由几何求和也成立。于是[普通二点增长判据 (3)](outerleg.md)给非高斯重构子列。当前严格下界尚不能给出这个固定的增长幂。作为数列检查，若仅在上面的求和关系中取 $a_i=v_i=\log(i+2)$，则 (1)–(2) 和外环混合下界都允许，而 $\sum_{j\le i}a_j^2/a_i^2$ 发散。这只是说明求和信息的局限，不是格点反例。

如果采用所有标度极限四点满足 Wick 分解的反设，另一路[单条触面迹的容量判据](rootcore.md)把所需比较等价地归到一条按质量选出的真实触面迹上。[深部容量](deepcapacity.md)和[自由孔集](freehole.md)控制全部大尺度上的部分删除误差，[首达测度](firstsurface.md)及[两侧余项](feedback.md)仍未把删点集的自由核换成全图核在该集合上的限制。这一处若能得到一致比较，可望直接控制内层总和相对于末层的大小。以上推导尚未给出固定端扭转刚度的上界，也未扩展到全部 $O(N)$。
