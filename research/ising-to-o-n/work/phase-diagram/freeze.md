# Q1　固定横向高斯记录后的临界点

令 $m_t=m_*(t)$，$\nu_t^v$ 为磁化向量 $m_t v$ 的平移遍历态，$|v|=1$。取 $N\ge3$。给定纵轴 $X$，按[高斯记录](signal.md)在全格近邻边上独立加噪，写
$$
 G_{ij}=u_i+u_j+t^{-1/2}\xi_{ij},\qquad
 a_i=\left|\sum_{j\sim i}G_{ij}\right|,\qquad s_i=(X_i,u_i).
$$
记联合律为 $\widehat\nu_t^v$。边长 $l$ 的立方体 $\Lambda$ 体积为 $V$。对任意非负记录 $a$，在盒内用[条件核 (4)](signal.md)，$d_i=6$，无体场，盒外边界纵自旋全部为 $+1$，即边界缩放自旋为 $+\sqrt t$。定义
$$
        A_{t,\Lambda}(a)=\frac1V\sum_{i\in\Lambda}
                 \langle b_i\sigma_i\rangle^+_{t,a,\Lambda},
                    \qquad b_i=\sqrt t\, |X_i|.
$$
固定记录后，只重新计算盒内标量模型。取沿同一中心的增长盒，令
$$
    t_c(a)=\inf\{t>0:\liminf_l A_{t,\Lambda}(a)>0\}.
$$

**定理。** 若 $m_\alpha>0$，选取与纯态磁化正交的纵轴 $X$，即 $v_X=0$。则
$$
 \boxed{\qquad t_c(a)=\alpha\qquad
               \widehat\nu_\alpha^v\text{ 几乎处处} .\qquad}          \tag{1}
$$
在 $t\le\alpha$ 时 $A$ 趋零，而在每个 $t>\alpha$ 时
$$
 \liminf_l A_{t,\Lambda}(a)\ge
  \sqrt\alpha\,m_\alpha\sin\!\left(
       \min\left\{\frac\pi2,\frac{c_N}{12}
                            (\alpha^{-1}-t^{-1})\right\}\right),
 \qquad c_N=\frac{2N-5}{4}.                                         \tag{2}
$$
本页 $c_N$ 专指记录的余量。这里的临界点是固定记录下正边界盒平均开始严格为正的阈值。

## 一　无界记录的一致余量

对任意 $0<\alpha<t$，有
$$
 \boxed{\quad a'_i\le a_i+c_N(\alpha^{-1}-t^{-1})\quad(\forall i)
                 \quad\Longrightarrow\quad
                 A_{t,\Lambda}(a')\ge A_{\alpha,\Lambda}(a) .\quad}  \tag{3}
$$
事实上[条件随机序 (2)–(3)](signal.md)在同样放宽记录后仍成立，包括一般有限图。正边界在条件核中给每个接到盒外的内点增加非负符号场系数 $\sqrt t$ 乘出盒键数，系数随 $t$ 增加。由符号 Griffiths 和振幅 FKG 可在比较后再提高该系数。

沿 $a(t)=a(\alpha)+c_N(\alpha^{-1}-t^{-1})$ 只须检查单点危险率。沿用原文的 $f_k,R_k,D,D_*,p$，导数改沿此曲线，$k=N-1,\ s=ta(t),\ z=t a(t)^2(t-b^2)$。首先
$$
       t(D_*-D(0))=\tfrac12-(s+c_N)(f_k(s)-f_{k+1}(s))>0 .
$$
为证严格性，令 $w=s(f_k-f_{k+1})$，用屏障 $B=s/[2(s+c_N)]$。在零附近 $w=O(s^2)<B$，在正接触点由[球面微分式](signal.md#零点与内部得分)有
$$
 4(s+c_N)^2(B'-w')
  =(2k-3)s+(2k-2)c_N-4c_N(s+c_N) f_{k+1}(s)>0 ,
$$
末步用 $4c_N=2k-3$ 及 $f_{k+1}<1$。故不能首次接触。

其次对 $s>0$，
$$
     tD(b)=p s^2/z+
             \tfrac12[s^2+(1+2c_N/s)z]R_k(z).
$$
设 $d=1+2c_N/s$。在原文的正留数有理逼近中，每个分式对 $z$ 求导后的符号由 $d\lambda_\ell-s^2$ 决定。乘 $(z+s^2/d)^2$ 后导数各项均非降，故得分仍至多先降后升。照[上尾比论证](signal.md#从得分到上尾)即得沿曲线的危险率比较，$a(\alpha)=0$ 时由连续性放开起点。再逐点替换并降低记录即得 (3)。

## 二　从标量模型恢复纵磁化

对任意方向 $v$，
$$
     \boxed{\qquad A_{t,\Lambda}(a)\longrightarrow
             \sqrt t\,m_t|v_X| \quad
                 \widehat\nu_t^v\text{ 几乎处处} .\qquad}            \tag{4}
$$
给定全部 $G$ 和盒外自旋，盒内真实纵自旋的条件核仍为[高斯记录式 (4)](signal.md)，只需用真实外部纵边界。这由原自旋 DLR 乘上接触盒的有限多条高斯似然可见，包含出盒边。将纵边界改成全正，条件密度比在 $e^{\pm C_t l^2}$ 之间。

实际上任意外部纵边界下盒内每点的纵均值绝对值都不超过全正边界的对应均值。固定各 $b_i$ 时，真实符号场为 $b_i d_i'$，最大场为 $b_i d_i^+$，$|d_i'|\le d_i^+$。符号单调性给一阶比较，[混号场比较](../embedding/association/sandwich.md)给内部边二点上界。对两种符号配分之比 $Z'/Z^+$ 的对数逐个 $b_i$ 求导，每条内部边贡献非正，本点场项由 $d_i'\langle\sigma_i\rangle'\le d_i^+\langle\sigma_i\rangle^+$ 也非正。故真实振幅律由正边界振幅律乘一个非增函数再归一化得到。后者满足 FKG，且正边界下 $b_i\langle\sigma_i\rangle^+$ 随各振幅非降，比较传至积分后。于是
$$
       A_{t,\Lambda}/\sqrt t\ge
        \left|\frac1V\sum_{i\in\Lambda}
                      \mathbb E(X_i\mid G)\right|\longrightarrow m_t|v_X| .
$$
这里用协变版本的条件期望与遍历定理，独立边噪声是混合过程，与平移遍历态的乘积仍遍历。

上界要同时读出横向均值。令
$$
       B_\Lambda=\frac1{12V}
                     \sum_{i\in\Lambda}\sum_{j\sim i} G_{ij}.
$$
它等于盒内 $u$ 平均加上范数至多 $C/l$ 的自旋边界误差和一个独立于自旋的高斯误差，后者每分量方差至多 $C_t/V$。所以 $B_\Lambda\to m_t v_\perp$ 几乎处处。
对任意零场 Gibbs 态及其边报告，任意单位向量 $d=(d_X,d_\perp)$ 和 $0\le q\le1$，有
$$
 \mathbb E\exp\left[qV\left(d_X A_{t,\Lambda}/\sqrt t+
                                       d_\perp\cdot B_\Lambda\right)\right]
   \le e^{C_t l^2+C_t q^2 V}
          \frac{Z_{\Lambda,t}(q)}{Z_{\Lambda,t}(0)} .               \tag{5}
$$
$Z$ 是自由盒沿 $X$ 的均匀场配分。确实 $B_\Lambda$ 对报告可测，在给定报告和盒外自旋时用正边界 Jensen，再用条件密度比还原真实纵自旋。此后才展开 $B_\Lambda$，独立噪声可直接积分。余下的自旋指数矩沿方向 $d$，用原模型 DLR 去掉盒外作用再整体旋转，得到 (5)。若 $d_\perp=0$，可去掉 $C_t q^2 V$。

由极限压强 $p_t'(0+)=m_t$，在每个固定方向大于 $m_t$ 任一正量的上偏差均有体积指数界，取充分小 $q>0$ 即可。在可数稠密方向上用 Borel–Cantelli 得
$$
             \limsup_l |(A_{t,\Lambda}/\sqrt t,B_\Lambda)|\le m_t .
$$
结合横向极限和下界即得 (4)。

## 三　正交方向的阈值

取 $\alpha$ 有序，$v_X=0$。由 (4) 和 (3) 知在所有 $t\le\alpha$ 有 $A_{t,\Lambda}(a)\to0$。在 $X,v$ 平面把整份原自旋朝 $X$ 旋转 $\varphi\in(0,\pi/2]$，保留同一份边噪声，得到原逆温 $\alpha$ 的新记录 $a^\varphi$。新磁化的纵分量为 $m_\alpha\sin\varphi$。有逐点确定界
$$
                     |a_i-a_i^\varphi|\le 12\varphi,
$$
因为每个自旋的位移至多为 $\varphi$，每条入射边有两个自旋，噪声完全抵消。对 $12\varphi\le c_N(\alpha^{-1}-t^{-1})$，(3) 给出
$$
         A_{t,\Lambda}(a)\ge A_{\alpha,\Lambda}(a^\varphi).
$$
在可数稠密角上同时使用 (4)，从下逼近所需角度，就得到同时对所有 $t>\alpha$ 的 (2)，因而得 (1)。

## 四　重入须移动多少记录

令 $\theta>\alpha$，$\eta=c_N(\alpha^{-1}-\theta^{-1})$。给定 $0<\lambda<1$，令
$$
 \varphi=\min\{\pi/2,\lambda\eta/12\},\qquad
 u_*=\sqrt{\alpha/\theta}\,m_\alpha\sin\varphi,\qquad
 d_\Lambda(a,a')=\frac1V\sum_{i\in\Lambda}
                      [a'_i-a_i-(1-\lambda)\eta]_+ .
$$
取任一全格耦合，第一边缘为上述原温度的纯横向记录，第二边缘为 $\theta$ 下任一零场 Gibbs 态的报告记录。则几乎处处有
$$
 \boxed{\quad
  2\theta\liminf_l d_\Lambda(a,a')\ \ge\
   \sup_{0\le q\le1}\{q u_*-p_\theta(q)+p_\theta(0)\} .
 \quad}                                                            \tag{6}
$$
特别在重入时右侧严格正。

证明时可用原报告与自旋给定 $a$ 的条件律扩充耦合。令 $a''_i=\min(a'_i,a_i+(1-\lambda)\eta)$，则 $a''_i\le a^\varphi_i+\eta$，所以 $A_{\theta,\Lambda}(a'')\ge A_{\alpha,\Lambda}(a^\varphi)$。
记 $\mathcal L_q(a')$ 为正边界标量核下 $\exp(q\sum_{i\in\Lambda} b_i\sigma_i/\sqrt\theta)$ 的期望。由 $\log\Phi_{N-1}$ 一 Lipschitz，单点记录改变对对数权的影响至多 $\theta|a'_i-a''_i|$。比较分子、分母再用 Jensen 得
$$
 \frac1V\log\mathcal L_q(a')\ge -2\theta d_\Lambda(a,a')
                        +q A_{\alpha,\Lambda}(a^\varphi)/\sqrt\theta .
$$
另一方面，(5) 的纯纵向证明在 Jensen 前给出
$\mathbb E\mathcal L_q(a')\le e^{C_\theta l^2}Z_{\Lambda,\theta}(q)/Z_{\Lambda,\theta}(0)$。由 Markov 和 Borel–Cantelli，左端上极限至多 $p_\theta(q)-p_\theta(0)$。在有理 $q$ 上同时使用，再由 (4) 和连续性得 (6)。

这允许从原温度**纵磁化恰为零**的方向出发，仍给每点保留正的统一移动余量。(1) 比较的是同一张无限记录下的一族标量核。真实变温同时改变记录律。尚未证明存在使 (6) 左端足够小的耦合。
