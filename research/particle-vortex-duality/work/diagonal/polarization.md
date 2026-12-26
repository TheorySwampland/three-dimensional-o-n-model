# 从正裸质量向零移动时的全频极化和角留数

**研究推导，待复核。** 用[一枚标记闭桥的公式](marked.md#结论)和[刚度等式](saturation.md#结论)。每个格距首先按原作用取热力学极限。写 $g$ 为格点电荷，$\lambda$ 为格点四次系数，站点权在吸收跳跃对角后为
$e^{-(3+\nu)y-\lambda y^2}dy$。假定
$$
               \nu\downarrow0,\qquad
       0<\lambda\le c_0\nu,\qquad 0<g^2\le C_0\nu,
$$
$c_0$ 充分小，$C_0$ 任意固定。令
$$
      \mu=\sqrt{2\big(\nu+(8\lambda+g^2)G_*\big)},\qquad
      \Pi_1(s)=\frac1{2\pi}\int_0^1
                          \big(\sqrt{1+x(1-x)s}-1\big)\,dx .
$$
商 $\Pi_1(s)/s$ 在零点取 $1/(24\pi)$。$\mu$ 是此式的格步参数，未将它识别为某一真实粒子的谱底。

## 结论

按边中点 Fourier 约定，$\Sigma$ 为无限格上真磁通除以 $\sqrt c$ 后的协方差乘子，$P(p)$ 为格上无散投影，$c=g^2/(4\pi^2)$。则
$$
 \boxed{\quad
     \sup_{0\ne p\in[-\pi,\pi]^3}
     \left\|\frac{\mu}{g^2}(P(p)-\Sigma(p))
              -\frac{\Pi_1(|p|^2/\mu^2)}{|p|^2/\mu^2}\,P(p)\right\|
                                                        \to0 .
       \quad}                                                       \tag{1}
$$
特别，对[固定格距的零动量系数](../current/zone.md#结论)及[反荷二点](saturation.md#结论)，
$$
  \begin{aligned}
         1-w&\sim \frac{g^2}{24\pi\mu},\\
   \frac{c}{b^2}\lim_{|x|\to\infty}4\pi|x|
                   \left(\frac{z_b(x)}{m_b}-1\right)-1
               &\sim \frac{g^2}{24\pi\mu},\qquad b\ne0 .
  \end{aligned}                                                      \tag{2}
$$
第二行的 $m_b$ 是裸平台，空间极限在固定格距取。真空磁通的 (1) 允许任意频率和格距联动。

## 自由标量的格步计算

令 $s=\mu^2/2$，$A(k)=s+\sum_i(1-\cos k_i)$，积分在第一基本胞以 $d^3k/(2\pi)^3$ 计。对[自由 Hessian](marked.md#结论)有
$$
   K^{(s)}_{ij}(p)
     =\int \sin k_i\sin k_j
         \left[\frac1{A(k)^2}
            -\frac1{A(k-p/2)A(k+p/2)}\right]\,dk .                 \tag{3}
$$
确实复高斯积分给负对数配分 $\operatorname{Tr}\log A(b)$ 加常数，$A(b)$ 在有向边为 $-e^{ib_l}/2$ 及其反向共轭。对中点平面波求一次导，连接 $k-p/2$ 到 $k+p/2$ 的矩阵元为 $\sin k_i$。第二次在反向波求导，迹的直接项为 $\delta_{ij}\int\cos k_i/A(k)$。在周期胞对 $k_j$ 分部积分得到 (3)。格上梯度移位不变性也给 $K^{(s)}(p)d(p)=0$。


对 $p=\mu q$，在有界 $q$ 集上一致地，
$$
       \mu^{-1}K^{(s)}(\mu q)
            =\Pi_1(|q|^2)\Pi_T(q)+o(1)|q|^2 .                     \tag{4}
$$
先令 $k=\mu l$，(3) 的极限为
$$
  4\int_{\mathbb R^3} l_i l_j\left[
       \frac1{(1+|l|^2)^2}-
       \frac1{(1+|l-q/2|^2)(1+|l+q/2|^2)}\right]
                                               \frac{d^3l}{(2\pi)^3}.
$$
可连同 $q$ 的一、二阶导数一起传递。具体对 $|q|\le D$，当 $|l|\ge4D+4$ 时，$\mu^{-2}A(\mu(l\pm q/2))$ 与 $1+|l|^2$ 一致可比，其前两阶导数分别至多 $C(1+|l|),C$。因两项在 $q=0$ 相消且一阶也相消，被积函数及一、二阶导数受 $C_D(1+|l|)^{-4}$ 控制；其余为有界区域上的一致光滑收敛。由零点两次消失，误差确有 (4) 的 $|q|^2$。

极限横向且旋转协变，取垂直于 $q$ 的单位向量 $e$ 只算该方向。用 $1/(ab)=\int_0^1[xa+(1-x)b]^{-2}dx$，平移 $q$ 方向的积分变量，$l\cdot e$ 不变。此平移可先在沿 $q$ 的一维积分进行，再积横向变量，原两项之差绝对可积。记 $m_x=\sqrt{1+x(1-x)|q|^2}$。用
$$
          \int_{\mathbb R^3}
                \frac{(l\cdot e)^2}{(|l|^2+m^2)^3}
                        \frac{d^3l}{(2\pi)^3}=\frac1{32\pi m}
$$
在 $m$ 从一到 $m_x$ 积分即得到 $\int_0^1(m_x-1)dx/(2\pi)$。

还需离开有界 $q$ 区。对 $\mu\le |p|\le c$，在 $|k|>2|p|$ 用相反位移的一阶抵消，积分至多
$C|p|^2\int_{2|p|}^C r^{-2}\,dr\le C'|p|$。
在 $|k|\le2|p|$，第一项直接积 $C/|k|^2$。第二项的两奇点间距 $|p|$，故一分母至少为 $c'|p|^2$，正弦乘积至多 $C |p|^2$，对另一分母倒数积分同样付 $C|p|$。对 $|p|\ge c$，两个环面奇点仍相隔固定距离，得常数界。因此
$$
             \sup_{|p|\ge D\mu}
                      \mu\,\|K^{(s)}(p)\|/\Lambda(p)\le C/D
                                          \qquad(D\ge1).           \tag{5}
$$
这里 $\Lambda(p)=\|d(p)\|^2$。目标函数 $\Pi_1(v^2)/v^2$ 也至多 $C/v$。由 (4)–(5) 与 $\Lambda(p)=|p|^2(1+O(|p|^2))$，取任一格横向单位向量 $u_p$，
$$
     \sup_{p\ne0}
       \left|\frac{\mu\,u_p^* K^{(s)}(p)u_p}{\Lambda(p)}
              -\frac{\Pi_1(|p|^2/\mu^2)}{|p|^2/\mu^2}\right|\to0 .
$$
这里 $u_p$ 与普通 $p$ 的夹角距直角为 $O(|p|^2)$，只在零频附近需要这一性质。


## 乘子求逆与物理换算

在[均化公式 (3)](resolvent.md#单频率的分解)中，
$\Sigma=a(P\mathcal A P)^{-1}_{P}$。
按[标记桥 (2)](marked.md#结论)，$P(\mathcal A-aI)P/(2\pi)^2$ 的单位二次型等于上节自由式加 $o(\mu^{-1})$，只需取 $u_p=R(p)^*h/\sqrt{\Lambda(p)}$。故 $P(\mathcal A-aI)P/a$ 的范数为 $O(g^2/\mu)=o(1)$。取逆到一阶，乘 $\mu/g^2$ 后余项趋零，得到 (1)。由[零频连续的有效矩阵](resolvent.md#结论)，趋零动量极限给 (2) 第一行，第二行再用[整数点荷的远距公式](saturation.md#结论)。

固定 GG 参数 $e,\kappa,d$，$g^2=e^2\epsilon$，$\lambda=\kappa g^2$。在每层冻结中心上加物理质量平方 $t_N$。若
$$
               C_\kappa e^2/\epsilon\le t_N,\qquad
                              t_N\epsilon^2\to0
$$
且常数充分大，按[反项首项 (1)](counterterm.md)有
$$
          \nu=\tfrac12t_N\epsilon^2-(8\kappa+1)G_* g^2
                              +O_{e,d,\kappa}((N+1)g^4) .
$$
所以本页条件成立，$\mu/(\epsilon\sqrt{t_N})\to1$。因此
$$
                     1-w_N\sim \frac{e^2}{24\pi\sqrt{t_N}} .
$$
这里 $w_N$ 是每个格距先读零动量。对 (1) 中的两处 $\mu$ 也可直接换为 $\epsilon\sqrt{t_N}$，因为 $\Pi_1(s)/s$ 在 $[0,\infty]$ 连续。这个窗口接上了[先去格距后升质量的极化](../convex/residue.md#结论)，保留了首阶系数。未覆盖 $t_N\to\infty$ 且 $t_N\epsilon\to0$ 的全部联动序列。
