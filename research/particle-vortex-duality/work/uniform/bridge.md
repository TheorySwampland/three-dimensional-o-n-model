# 旋度平方的质量响应沿传播全长增长

**研究推导，待复核。** 下面检验[齐次软标量的质量插入](thermal.md#同一列的用法)在严格冻结端的长距离效应。最近邻偶极上已经有[非零局部响应](strict.md)，还需排除一对远端荷只在两个端点附近有此响应的可能。以下考察固定的 Villain 无序参数，先求冻结端的一阶插入，再送距离。

## 结论

保留[全格 Villain 的磁质量](slope.md)记号 $M,H_r,A$，$0<c_0\le c<c_\chi$。令 $T=*d$。对任意有限中性荷表 $q$ 定义
$$
    D_q(h)=[q;(h,N)^2]-[q;1][0;(h,N)^2],
        \qquad h\text{ 为实边表}.
$$
$N$ 是冻结的整数流。方括号始终除以无荷配分。对时间距离 $r\ge1$ 置
$$
    B_r=\sum_{y\in\Pi_r}\sum_l D_{0-y}(T\mathbf1_l).
$$
在荷表下标中，用格点名表示对应点质量。$l$ 遍历原格全部链。则存在只依赖 $c_0$ 的正常数 $a,C$ 使
$$
\boxed{\begin{aligned}
 a M^5\sum_{t=1}^{r-1} H_t H_{r-t}-C H_r
       &\le B_r\le C\sum_{t\in\mathbb Z} H_t H_{r-t},\\
 a M^5 A
       &\le \liminf_{r\to\infty}\frac{B_r}{r H_r}
        \le \limsup_{r\to\infty}\frac{B_r}{r H_r}\le C A .
\end{aligned}}                                                     \tag{1}
$$
实际上，下界可只保留距两端各至少 $\lfloor r/4\rfloor$ 的中间一段链，代价见末节。每项都非负。这里没有取固定 $v$ 后先送距离的质量导数极限。

## 正向过点流的一次插入

取任一格点 $u$，置 $u_\pm=u\pm e_2$，$b_u$ 是两条向上键 $u_-\to u$ 和 $u\to u_+$ 的示性表之和。若 $y$ 严格在平面 $x_2=u_2$ 的上方，则
$$
    [u-y;(b_u,N)]\ge
                a\big(G_c(y-u_+)-G_c(y-u_-)\big).                  \tag{2}
$$
用的是同一条 Villain 键的真实整数流。以下在关于该过点平面对称的自由盒上证明，随后耗尽。按[冻结角流约定](../lattice/villain.md#从余弦串联传递配对)记 $j(t)=-V'_c(t)/V_c(t)$。左侧等于
$$
    E\sin(\theta_y-\theta_u)
       \big(j(\theta_{u_+}-\theta_u)-j(\theta_{u_-}-\theta_u)\big).
$$
把每个镜像点对的角写为 $\alpha_x\pm\gamma_x$，选独立 Haar 先验，镜上取 $\gamma=0$。令 $v=u_+$。对 $uv$ 这一对键写 $W=\cos(\alpha_v-\alpha_u)$，$p=\cos\gamma_v$。按[三重积](../lattice/villain.md#三重积带来的镜像不等式)，权除常数为
$$
       F(W,p)=\prod_{j\ge1}P_j(W,p),\qquad
       P_j=1-a_j^2+2a_j Wp+a_j^2(W^2+p^2),
       \quad a_j=\frac{2z^{2j-1}}{1+z^{4j-2}},\quad
                z=e^{-1/(2c)} .
$$
别的成对键同式，$W,p$ 分别取两种角的相邻余弦。镜上单键是正的因子 $1+a_j W$ 的积。沿全体 $\gamma$ 反号取奇部，在原积分中，左侧等于把 $F$ 替成
$$
       \cos(\alpha_y-\alpha_u)\sin\gamma_y\sin\gamma_v
                                             \partial_p F(W,p) .
$$

这里可在非负符号展开中作比较。固定各 $\alpha,\gamma$ 的余弦、正弦的绝对值，余下相应符号独立公平，镜上角 $\gamma=0$ 除外。把各符号平方消去后，用 $\preceq$ 比较每个符号单项式的系数。各 $W,p$ 以及 $P_j$ 的系数非负。我们有
$$
                        W F\preceq C\partial_p F.                  \tag{3}
$$
只需保留两个因子。$W$ 是两个符号单项式的和，系数在 $[0,1]$ 内，$p$ 只有一项。$W P_1 P_2$ 中 $W^k p^l$ 的 $k+l$ 是奇数，$k\ge1$。奇次 $W$ 按系数至多常数倍 $W$，偶次至多常数倍 $1+W^2$，因为次数至多五，每个剩余符号的相应绝对值因子至少还出现一次。$p$ 的正偶次至多一，奇次至多 $p$。故 $W P_1 P_2\preceq C(W+p+W^2p)$。另一方面
$\partial_p P_1\,P_2=2a_1(W+a_1p)P_2$
包含这三项，系数在所给参数段有共同正下界。恢复其余因子即得 (3)。可先在有限乘积中作此比较，再由一阶导数的一致收敛取极限。

其余权、$\cos(\alpha_y-\alpha_u)$ 和两正弦的乘积均有非负符号系数，故 (3) 给原读数以下界
$$
    a E\cos(\alpha_y-\alpha_u)\cos(\alpha_v-\alpha_u)
                                    \sin\gamma_y\sin\gamma_v .
$$
两个余弦相乘保留 $\cos(\alpha_y-\alpha_v)/2$ 仍是下界。因为另一项 $\cos(\alpha_y+\alpha_v-2\alpha_u)/2$ 也给非负积分，把全部 $P_j$ 按 $W,p$ 幂展开，先积 $\alpha$ 用非负 Fourier 系数，再积 $\gamma$ 用非负符号系数即可。而
$$
    G_c(y-u_+)-G_c(y-u_-)
        =2 E\cos(\alpha_y-\alpha_v)\sin\gamma_y\sin\gamma_v.
$$
这证明 (2)，含 $y=v$。

## 在两份荷表之间取 Gram 配对

对每一对 $x\in\Pi_0,y\in\Pi_r$ 各取一份[和差核](bracket.md#冻结矩阵的序)的 Hilbert 空间，两个副本均用冻结 $c$。只取有限支撑实线性函数与常数，按[带荷局部极限](threshold.md#正外权与完整整数窗)传入。将这些空间按 $x,y$ 作正交直和。固定 $u\in\Pi_t$，$1\le t<r$。在每个分量放入两枚向量
$$
    J_u^{xy}=(x-y,(b_u,\cdot)),\qquad
    P_u^{xy}=(2u-x-y,1).
$$
记直和为 $J_u,P_u$，$H=H_tH_{r-t}$。则有
$$
 \begin{gathered}
       \|J_u\|^2\le C H,\qquad
       0\le (P_u,P_w)\le2 H G_c(u-w)\quad(w\in\Pi_t),\\
                         (J_u,P_u)\ge a M H .                      \tag{4}
 \end{gathered}
$$
第一式里 $\|J_u^{xy}\|^2=D_{x-y}(b_u)$。对单边 $e=ij$，在有限图有
$$
    D_{x-y}(\mathbf1_e)
        =2c^2\partial_{c_e}G(x,y)
        \le C\big(G(x,i)G(y,j)+G(x,j)G(y,i)\big)
$$
由[删边上界 (4)](slope.md#一条边的上下导数)。耗尽后按 $x,y$ 求和，并用[一访式 (3)](slope.md#整层原子)给 $H_{j\pm1}\le C H_j$。两条键合并用半正定性。第二式的每个分量恰为
$$
       [u+w-x-y;1]\,G_c(u-w),
$$
由[指定端配对](threshold.md#直接以整数穿面系数截断)上界再求和即可。这两式也说明直和向量确实存在。

关键是第三式。其分量为
$$
   [u-y;(b_u,N)]G_c(x-u)
       +G_c(y-u)[x-u;(b_u,N)] .
$$
对第二项用时间反射和共轭后的 (2)，求和给下界
$$
 a\big[H_t(H_{r-t-1}-H_{r-t+1})+
                        H_{r-t}(H_{t-1}-H_{t+1})\big]\ge a' M H .
$$
这里 $H_n$ 为 $[0,e^{-M}]$ 上正谱的矩，故 $H_{n-1}-H_{n+1}\ge 2\sinh(M) H_n$。

## 强制横向差分

在平面上以 $u$ 为中心，对半径 $L$ 的正方形作平均，记作 $\overline P_u,\overline J_u$。由[轴频率界](slope.md#整层原子)，
$$
        H_0=\int_{-\pi}^\pi\widehat G_c(se_2)\frac{ds}{2\pi}
               \le C\int_0^\pi\min(M^{-2},s^{-2})\,ds\le C/M .
$$
因此 (4) 给 $\|\overline P_u\|^2\le C H/(ML^2)$。横向平移只会同时重排直和分量，故
$$
     |(\overline J_u,P_u)|=|(J_u,\overline P_u)|
                                  \le C H/(L\sqrt M).
$$
取 $L=\lceil C_1 M^{-3/2}\rceil$，$C_1$ 足够大，得到
$$
       \|J_u-\overline J_u\|^2\ge a M^2 H.
$$
另一方面以横向两根坐标逐步移动，各单位差分的范数只依赖方向，故
$$
     \sum_{i=0,1}\|J_{u+e_i}-J_u\|^2
                       \ge a M^2 H/L^2\ge a' M^5 H .               \tag{5}
$$
直接用同一个端点荷表 $x-y$ 的常数向量，未必有 (4) 中的横向可和性。两枚荷 $2u-x-y$、$2w-x-y$ 的差恰好留下一对 $u-w$，这是此处可取平均的原因。

## 全长求和与中间截断

对 (5) 的 $t=1,\ldots,r-1$ 求和。固定 $u$ 横向坐标为零。把每一项中的 $x$ 平移到原点，则对 $x,y$ 的两次平面和变成对第一端在原点的 $y$ 及键位置的两次平面和。$b_u$ 是两根法向键之和，故左侧至多
$$
     4\sum_{y\in\Pi_r}\sum_{e,i} D_{0-y}(\mathbf1_{e+e_i}-\mathbf1_e).
$$
这里可取全部方向 $i$ 及全部正向键 $e$。由 (4) 前后的单边导数上界，各 $D_q$ 的迹有限。离散恒等式
$$
              TT^\mathsf T+\partial^\mathsf T\partial
                     =-\Delta_{\mathrm{edge}}
$$
取每个分量上的正 Laplace。于是最后的双重迹之和为 $4(B_r+2H_r)$，因为 $\partial N=q$ 逐配置且真空散度零。上界直接用 $\|T\|^2\le12$ 及同一导数上界。得到 (1) 第一行。由 $H_n e^{M|n|}\downarrow A$ 在非负半轴的收敛，所给卷积和除以 $rH_r$ 后趋于 $A$，外侧指数尾消失，得到第二行。

还可仅对 $r/3\le t\le2r/3$ 用 (5)，把每个 $D_q$ 的 Gram 向量场乘时间截断 $\eta$。令它在这段及相邻两层取一，在 $[r/4,3r/4]$ 外为零，逐步差至多 $C/r$。对截断后的向量场使用同一离散恒等式，散度和旋度的乘积差各付 $C r^{-2}\operatorname{tr}D_q$。其中原散度只在两端，已被截掉。将旋度中不含截断差的部分按链平方相加，至多为中间区间向外各扩两层后的 $\sum_l D_q(T\mathbf1_l)$。故只保留 $[\lfloor r/4\rfloor-2,\lceil3r/4\rceil+2]$ 的链，(1) 第二行的正下界仍成立，允许改变绝对常数。也可把分点取在中间两区间的更内侧，使最终链全在 $[r/4,3r/4]$。

## 极限次序

由[局部质量首项](thermal.md#结论)，先对有限端点、有限质量窗在原齐次模型上求真实导数，乘 $v^4$ 并令 $v\to\infty$，再扩大横窗、沿层求和，最后送 $r\to\infty$。此时 (1) 表明中间部位的总响应除以 $r H_r$ 后仍严格正，按全格统一二次项的换算系数为 $1/(16\pi^2\lambda c^2)$。两次窗口耗尽只用非负性和上面的迹界。尚未把这个斜率与固定软半径下先取远距的 $M_{1,v}$ 微分交换，临界附近 $M^5$ 的损失也未去掉。
