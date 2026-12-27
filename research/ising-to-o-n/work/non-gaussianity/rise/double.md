# 同窗双臂和直连桥二访的相对比较

**研究推导，待复核。** 三维最近邻零场球面，$N=3,4$，先在偶周期磁化率端点取原温度周期热力学极限，假设 W。取[有效图](../frame/baseline.md#如何取有效尺度极限) $q$，宽二荷纪录 $3/2<\rho<2$ 和严格向外幂。使用[普通分母的高矩](../harmonic/fieldclock.md)、[有序二访的联合总变差](../flux/rowwise.md)和[同一位置的两次三角](joint.md)。不需要三荷纪录、二荷比正底或单一质量极限。

## 结论

在内盒 $D$ 取 $F=\mathbf1_D/(s^3\sqrt g)$，$g=g_s,\ b=b_s,\ d\ell=s^{-3}d\#$。任意两根非负外端 $U,P$，直连桥 $\mu=\mu^q_{U,P}$，两臂 $\Pi$ 在同一张表上各从 $U,P$ 接到 $F$。置
$$
       L=L_D=T_D/(s^3 b),\quad A=\int L\,d\mu>0,\quad
                  M=\|\Pi\|=\tfrac12\langle z_U z_P\bar z_F^2\rangle_q .
$$
$z$ 读含当前半径的前两实轴复坐标。则有如下等价关系，均沿同一有效列，
$$
 \boxed{\begin{aligned}
           M=o(A)
           &\quad\Longleftrightarrow\quad
             \int L^2\,d\mu=o(A)\\
           &\ \Longleftrightarrow\
             \frac{\langle z_U z_P\bar z_i^2\rangle_q}{2b A}
                     \longrightarrow0\quad\text{依格胞测度}.
 \end{aligned}}                                                     \tag{1}
$$
尤其若 $M\ge c_0 A$，则对某个 $c>0$，
$$
                 \mu\{c\le L\le c^{-1}\}\ge c A .                  \tag{2}
$$
证法是在[三处位置的比较](../frame/tiling.md#缺一枚外腿与缺一枚内腿)中只保留第三处位置的**固定光滑平均**。换两种次序后，弱腿的有序两访给系数二，而末图二荷圈的系数至多为一。这排除了二访消失时两条臂上仍有正时间的情形。不需要外端方差界或直连桥总质量的上界。

### 归一和小集

调到 $V_q(U,F)=1$，再调 $P$ 使 $A=1$。用[同点记号](joint.md)，有
$$
 \begin{gathered}
       h_i=V_q(U,i)/\sqrt g,\quad
       B_i=\langle z_U z_F\bar z_i^2\rangle_q/b,\qquad
       a_i=\langle z_U z_P\bar z_i^2\rangle_q/(2b),\\
       Q(i,j)=\langle z_U z_P\bar z_i\bar z_j\rangle_q/(2g),
           \qquad m_i=\int_D Q(i,j)d\ell(j),\quad
       x_i=\int (T_i^1+T_i^2)/b\,d\Pi .
 \end{gathered}
$$
本页 $Q$ 的总量是 $M$。有 $M\lesssim1$，并且 $L$ 在 $\mu$ 下、$H=L_D^1+L_D^2$ 在 $\Pi$ 下所有正整数阶积分有界。
确实[三分量的定价](../harmonic/companions.md)和[四分量的定价](price.md)所用的合计矩及小集矩，可统一由[局部高矩 (1)](../harmonic/fieldclock.md#全部实参数共用的高矩界)在零场给出。该处右边先用 $M+1$，再用[共同负腿](price.md#一枚共同负腿)及[双臂有界部分](bulk.md)排除 $1=o(M)$；两种分量数都适用。

若 $M\to0$，则 $\int x_i d\ell=o(1)$，而 $\int B_i d\ell$ 有界。由[同点时间 (1)](joint.md#结论)在 $B_i\le L_0$ 处 $a_i\lesssim_{L_0}x_i$，故 $a_i\to0$ 依格胞测度。若 $a_i\to0$ 依格胞测度，选 $\ell(E)\to0$ 使 $\int_{D\setminus E} a_i d\ell=o(1)$。对 $L_E$ 用带体积高矩，对 $L_{D\setminus E}$ 用一次小量与整盒高矩，两次插值即得 $\int L^2\,d\mu\to0$。假定余下的蕴涵失败，沿一列有
$$
                   \int L^2\,d\mu\to0,\qquad M\gtrsim1 .            \tag{3}
$$

由[近窗式 (1)](cap.md#局部不等式)，$m_i$ 一致可积。这里仍只用两种分量数均有的角词、交换及小集矩。由[两行乘积](pair.md#只用一根通常单位的弱端)有 $Q(i,j)\le 2m_i m_j/M$。
再在同一近窗式取整盒，先取 $\epsilon$ 充分小，有
$$
               \int x_i\,d\ell\gtrsim1 .                            \tag{4}
$$
$x_i$ 由局部高矩也一致可积。以下证明 (3) 与 (4) 矛盾。

## 读一处实际双臂时间

保留实际终点和一枚标记。以 $\Pi(k,j)$ 表两臂分别接未定标的格点 $k,j$，$p$ 为相应桥读完后的表。写
$$
 \begin{aligned}
   X_{ik}^{\,j}&=\frac{2}{b g}
      \left(\int T_i^1\,d\Pi(k,j)+\int T_i^2\,d\Pi(j,k)\right),\\
   P_i(j,k)&=\frac{2}{b g}\int T_i V_p(j,k)\,d\mu .
 \end{aligned}                                                       \tag{5}
$$
于是 $P_i(j,k)=P_i(k,j)$，$\iint X_{ik}^{\,j}d\ell(j)d\ell(k)=2x_i$。且
$$
     P_i(j,k)+X_{ik}^{\,j}
             =\frac{\langle z_U z_P\bar z_i^2 z_k\bar z_j\rangle_q}{b g}.
                                                                    \tag{6}
$$
这只是按 $k$ 接 $j$ 或接 $i$ 拆开。规定上标指**不带时间标记的臂**的终点。以 $f$ 代替 $k$ 表示对应密度按 $f\,d\ell$ 积分。以下 $f$ 是内盒中固定的光滑非负非零函数，其普通磁腿为 $z_f=\int f_k z_k\,d\ell(k)/\sqrt g$。

取 $I,J,K$ 三座紧内盒，法向互有正间隙，$i,j,k$ 分别在这三盒。
沿共同子列，$h_i$ 在 $D$ 强一次收敛于 $h>0$ 几乎处处，用[单弱端行](../frame/intercept.md#结论)及[正体积子集](../flux/visit.md#一访的正底)。可先以较大的光滑包络窗归一，再换到 $F$。令
$$
      E_s=\{i\in I:\ l\le h_i\le L_0,\quad
                          B_i,a_i,m_i\le L_0\}
$$
其中 $0<l<L_0<\infty$ 固定。先在此集合工作。

对 $i\in E_s$ 有
$$
       P_i(j,k)\le C,\qquad
       X_{ik}^{\,j}+X_{ij}^{\,k}
            \le C_{l,L_0}(1+h_j+h_k+m_j+m_k) .                     \tag{7}
$$
对第一项把 $j,k$ 这份[普通配对](../larger/ordinary.md#背景与普通响应)取出，余下为 $2a_i$。第二项在 (6) 上冻结 $U,-i$，与 $U,-i$ 交换，得
$$
    h_i\left[P_i(j,k)+X_{ik}^{\,j}\right]\lesssim
      a_i(h_i K_q(j,k)+h_j K_q(i,k))
        + Q(i,j)\frac{\langle z_U z_k\bar z_i^2\rangle_q}{b\sqrt g}
$$
其中 $K_q=V_q/g$。这也是[带背景三角 (2)](joint.md#一次空背景和一次带背景)把两份 $F$ 分别改成 $j,k$ 的平方上界。按[一访相对方向 (7)](../traceaxis/active.md#只需二荷探针的相对方向)，最后的分式至多
$$
       2 B_i\frac{\langle z_k z_F\bar z_i^2\rangle_q}
                       {\sqrt g\langle z_F^2\bar z_i^2\rangle_q}
                        \lesssim B_i .
$$
所用普通核、比值上界和分母下界均来自[分离角词](../frame/chamber.md#结论)。交换 $j,k$ 后同理。故在 $i\in E_s$ 的限制下，(5) 的三种密度在盒积上一致可积。

## 一枚第三处的光滑磁窗

固定支在 $K$ 的 $f$。令 $G_{ij}=G((i-j)/s)$ 为分离磁核，$p_f=G*f,\ h(f)=\int f h$。定义弱桥读数
$$
    R_{ij}(f)=\frac1{b^2}\int
           \langle z_i^2\bar z_j^2\rangle_p\,d\mu_{U,f}^q,\qquad
    S_{ij}(f)=\frac4{b^2}\int T_{i\to j}\,d\mu_{U,f}^q ,
$$
$T_{i\to j}$ 只取先 $i$ 后 $j$ 的实际二次时间。则
$$
 \begin{aligned}
       0\le R_{ij}(f)&\le G_{ij}^2 h(f)+o(1),\\
       S_{ij}(f)&=2 h_i G_{ij} p_f(j)+o_{L^1}(1),\\
       S_{ji}(f)&=2 h_j G_{ij} p_f(i)+o_{L^1}(1).
 \end{aligned}                                                       \tag{8}
$$
第一式把 $U,f$ 这一对着成第三实轴，由指定普通配对上控为初始真二荷核除以 $b^2$ 乘 $V_q(U,f)$，误差一致。
后两式正是[弱端的有序二访 (1)](../flux/rowwise.md#结论)，因 $4\alpha^2=2$。这里没有假设其终窗可以依赖 $i,j$。

按[三个独立零方向](../frame/tiling.md#缺一枚外腿与缺一枚内腿)取 $a,b_0,c$，两两 Lorentz 内积为一，写 $U_d$ 为[实三列](../frame/ray.md#定向的颜色)中的磁腿。用
$$
 \nu(Y)=\frac{\langle U_a(U)U_{b_0}(i)^2 U_c(j)Y\rangle_q}{b\sqrt g},
       \qquad A_*=U_a(P),\quad B_*=(\sqrt g/b)U_c(j).
$$
普通测试 $T_f(d)=U_d(f)$ 已带磁单位。按该处的配对恒等式，关于 $[a,d],[b_0,d],[c,d]$ 三个独立坐标，$-\nu(A_*T_f(d))$ 和 $-\nu(B_*T_f(d))$ 的两行是
$$
      \left(X_{ij}^{\,f}, X_{if}^{\,j}, P_i(j,f)\right),
               \qquad
      \left(R_{ij}(f), S_{ji}(f), S_{ij}(f)\right).                  \tag{9}
$$
两处位置 $j,f$ 都不是标记时，在 $P_i$ 中对称。另有
$$
          -\nu(A_* B_*)=\frac4{b^2}\int T_i T_j\,d\mu
                             =o_{L^1(I\times J)}(1) .
$$
最后一步用 (3)，实际六腿中两枚同向外端不能互配，两个位置必须都在直连桥上。

在 $i\in E_s$ 上，(9) 两行均依位置测度有界，即取充分大的固定上限可排除任意小体积，见 (7)–(8)。[同向引理](../frame/ray.md#定向的颜色)还需对一枚测试的 $-\nu(T_f(e)^2)$ 给同样的上界，$e$ 是时间方向。它至多为 $C_f(1+B_i+h_i+h_j)$。确实将 $i$ 的两腿同号，余下四枚普通腿按指定配法染色，只需有限种号表。把两枚 $i$ 的伙伴[共同取出](../../xy-cft/endpoint/groups.md#共同交换)，若含 $U$，该部分按 $b$ 除后用 $B_i$ 或 (7) 后的相对方向，余下两腿用普通核；若不含 $U$ 则用分离角词，余下用 $h_j$ 或 $V_q(U,f)$。格点 $j$ 在这里取普通单位 $1/\sqrt g$。因此 (9) 的二阶子式依测度趋零。否则可在违例集合中取两行和测试界均有界且 $-\nu(A_*B_*)\to0$ 的位置列，与只用一个测试的同向引理矛盾。图若不严格连通，可在逐个有限图上加趋零的正耦合，再取极限。

## 交换两个终点

记 $D_i(j,k)=P_i(j,k)/h_i$ 于 $i\in E_s$，其余置零。由 (7) 这在盒积上一致有界，且在 $j,k$ 间对称。对 (9) 用第三列消去比例，因 $i\in E_s$ 时 $2h_iG_{ij}p_f(j)$ 有正底，得
$$
 \begin{aligned}
    \mathbf1_{E_s}X_{ij}^{\,f}
       &\le\frac{G_{ij} h(f)}{2 p_f(j)} D_i(j,f)+o_{L^1}(1),\\
    \mathbf1_{E_s}X_{if}^{\,j}
       &=\frac{h_j p_f(i)}{p_f(j)}D_i(j,f)+o_{L^1}(1).
 \end{aligned}                                                       \tag{10}
$$
第一行指正部误差。由依测度趋零改为一次绝对误差，左边用 (7) 的一致可积性，右边用 $D_i$ 的界与 $h_j$ 的一致可积性。

沿共同子列，取 $D_i(j,k)$ 的弱星极限 $D(x,y,z)$，这里同名的三元函数与格盒由参数区别。取 $\mathbf1_{E_s}X_{ij}^{\,k}$ 的弱一次极限 $X(x,y,z)$，$x=i/s,y=j/s,z=k/s$。在 (10) 取极限，$h_j$ 强一次收敛，$p_f$ 连续且有正底，故
$$
     X(x,y,z)\le
        \frac{G(x-y) h(z)}{2G(y-z)} D(x,y,z)
$$
几乎处处。确实先对每一枚确定的 $f$ 保留积分不等式，再以可数份小球近似单位窗按 Lebesgue 微分取值。
对换 $J,K$ 用第二行，得到
$$
     X(x,y,z)=
        \frac{G(x-y)h(z)}{G(y-z)}D(x,z,y).
$$
两个右端恰差一倍，所以 $X=0$。这一步用到 $P_i$ 在两个终点间的精确对称。可在上述极限时用相同的 $E_s$，它只按 $i$ 定义。因而在每个法向分离盒积上，$\mathbf1_{E_s}X_{ij}^{\,k}$ 的总积分趋零。令 $l\downarrow0,\ L_0\uparrow\infty$，由 $h>0$ 几乎处处、各行的一次界及 $x_i$ 的一致可积性，可除去 $E_s$ 的限制。

## 去掉位置间隙

先去掉各位置靠在外边界的薄层。标记用 $x_i$ 一致可积，终点用 $m_i$ 一致可积及双臂上 $H$ 的二阶矩。两处终点法向相近的贡献也趋零，因为它们的对称联合密度是 $Q/M$，由 $Q\le 2m\otimes m/M$ 和 $M$ 正底即可控制该事件，再用 Cauchy。

标记与任一终点的高度差小于 $\delta s$ 时，对每份双臂取所有宽 $O(\delta s)$ 层的最大时间。用 $O(1/\delta)$ 个相邻层覆盖，按[薄层高矩](../harmonic/layerspread.md#任意集合与任意层)取固定 $0<\nu<1/2$ 与 $k\nu>1$，这份最大值的 $k$ 次积分在格距极限后至多 $C_k\delta^{k\nu-1}$。因此一次积分也趋零。

在固定间隙下取有限个法向分离盒积，再令间隙趋零，便得到 $\int x_i\,d\ell\to0$，与 (4) 矛盾。故 (1) 成立。若 $M\ge c_0 A$，(1) 给 $\int L^2d\mu\gtrsim A$，小时间用一次矩、大时间用三次矩截断即得 (2)。

特别在[真面幂次间隔](entry.md#在真面报告上得到两向比较)的有效入口，给定报告并按直连一访取样，这条桥本身在候选盒中仍有固定概率留下固定正定标时间。这里用的是直连桥的实际二访，与同窗双臂各有一访是两种读数。仍须识别切口前后时间的次序和分布。
