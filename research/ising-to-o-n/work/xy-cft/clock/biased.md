# 条件积上的错误环均值比本荷能量再多一个严格幂

**研究推导，待复核。** 接[两孔的支撑权 (1)](../pulse/weight.md#结论)和[完整环](rate.md#方片版本和单点质量)。用真空律 $p$，固定 $0<\rho<1$，$a=|\log\rho|$。在半径大约 $\rho^n,1$ 的两个正则同心方框间读取完整共同环 $c$，令 $p_c$ 为给定 $c$ 的整面条件律。用概率
$$
                 \mathbb Q_n=p(dc)\,p_c(dl)\,p_c(dl')
$$
抽两份整面，资料在 $c$ 上相同。局部实施相位表的两个值写作 $u,u'$。由[相位分解 (1)](../pulse/phase.md#按一只小孔的余面确定相位)，几乎处处 $u/u'$ 是一枚物理荷，以下用加法写 $u-u'=\eta$。给定 $c$ 后是同一个 $\Gamma$ 陪集的两个原子，不需要绝对零点。记本层律为 $\mu_c$，则
$$
             \mathbb Q_n\{u-u'=\eta\}
                      =\int\sum_t\mu_c(t)\mu_c(t-\eta)\,p(dc)
                      =q(S_\eta).
$$
最后一项为内片和整外部的真空条件积在该荷上的概率。

## 结论

取固定个基本倍率合成的一只开环，$B(l)$ 为其中的有界实 $A$ 读数，含共同磁角及可选的局部相位。可留严格端点余量。将这只环按从外至内的次序重复 $N$ 次，$B_j$ 为相应读数。在整段最内与最外各留充分大的固定比空白以容纳端点制备。取 $N$ 最大，故 $N=\kappa n+O(1)$，$\kappa>0$。令 $m_\eta=\nu_\eta^A(B)$，$\bar B_N=N^{-1}\sum_{j=1}^N B_j$。对任一 $\epsilon>0$，存在 $c_*>0$ 使
$$
  \boxed{\qquad
     \mathbb Q_n\left\{u-u'=\eta,\,
             |\bar B_N(l)-m_\eta|\ge\epsilon\right\}
                         \le C e^{-an(d_\eta+c_*)}.
          \qquad}                                                   \tag{1}
$$
同样可在 $l'$ 侧比较 $m_{-\eta}$。使用的是未除以该荷概率的估计，尚未在此假设它达到 $e^{-an d_\eta+o(n)}$。

## 保留乘子的正转移

把方框整体缩放到[整补两孔图](defect.md#一端是整个外部)的允许大小，内外边长为 $r,R$。固定 $0<\theta<1$。对
$$
                      H(l)=\exp\left(z\sum_{j=1}^N B_j(l)\right)
$$
取实 $z$。每一 $n$ 单独取原格极限，此时 $H$ 有界。
如[依阶数选参考及两样本公式 (3)–(4)](../pulse/weight.md#用同一对正算子测出全部荷)，取原格同层正投影的压缩
$$
              T_D\in M_{4r},\qquad T_E\in M_{R/5}' ,
$$
使两样本加权测度 $\mathbb Q'_n$ 满足
$$
             \mathbb Q_n(A_0)\le C_\theta
                                    \mathbb Q'_n(A_0)^\theta .       \tag{2}
$$
在这里 $A_0$ 可同时读相位差和第一面上所有 $B_j$。为明确这个扩充，取原格的同条件两样本，权重 $w_c(l)w_c(l')$ 对给定余面两样本的未加权律有足够的负矩，且二阶至多一。用单侧有界强代表读取各变量，未加权的联合收敛只须把两槽各自投影到余面。加权极限的存在可按紧值域取超滤，(2) 在连续测试的积分形式先由 Hölder 得到，再由正则性给事件。两阶界保证替换强代表的误差为零。

若 $v$ 是与上述相位表相应的局部实施者，在 $M_{4r}$ 上实施 $g$，支于 $M_{R/5}$ 内，则
$$
  \int H(l)v(l)\overline{v(l')}\,d\mathbb Q'_n
      =\langle \Omega,H v T_E T_D v^*\Omega\rangle
      =\langle T_E\Omega,H g T_D\Omega\rangle .
$$
第一步只是在左真空槽使用 $H$ 的强代表，第二步用 $H$ 与外端交换。可对任意有限相位乘积同样计算，故两样本加权相位差仍只取各荷，在每个 $\eta$ 上有
$$
    \int_{\{u-u'=\eta\}}H(l)\,d\mathbb Q'_n
           =\langle T_E\Omega,H Q_\eta T_D\Omega\rangle
           =\langle T_E\Omega,H X\Omega\rangle,\qquad
      X=T_D[\eta]\in M_{4r},\quad \|X\|\le1 .
                                                                    \tag{3}
$$
$Q_\eta$ 为物理荷投影，$T_D[\eta]$ 表对共轭作用取群 Fourier 分量。前式中 $g$ 是群酉，不是它在局部实施者上的标量。

## 端点费用与指数矩

取 $s=R/5$。如[模四分之一次幂的配对](../pulse/weight.md#模四分之一次幂给出谱尾)，(3) 的右端至多为
$$
                      \|x_s(H X)\|,\qquad
       x_s(Y)=L_{1/s}\Delta_s^{1/4}Y\Omega .
$$
设一只重复环的倍率为 $\sigma=\rho^{1/\kappa}$。在 $4r$ 与 $s$ 之间把这根向量按[有相位的传递 (3)](sense.md#带局部实施者的环算子)写为 $x_{4r}(X)$ 经过空白及 $N$ 份 $T_\eta(e^{zB})$ 的乘积。首向量范数至多一，空白总对数长度有界。
按[整份有界相位函数的范数](word.md#有限字母的转移)，
$$
     T_\eta(e^{z B})=\sigma^D|_{\mathcal K_\eta}
                              + zT_\eta(B)+O(z^2).
$$
故对小实数 $z$，
$$
     \|T_\eta(e^{z B})\|
         \le \sigma^{d_\eta}\exp(z m_\eta+C z^2).
$$
这是对最大奇异值的一阶展开，零处为单根且有隙，导数是底态矩阵元的实部。[平稳概率 (2)](word.md#带荷的平稳概率)给出系数，亦见[取实部后的上盖](sense.md#多圈同时观测)。所以
$$
       \int_{\{u-u'=\eta\}}H(l)\,d\mathbb Q'_n
                    \le C e^{-an d_\eta+N(z m_\eta+C z^2)} .
$$
取正负两个充分小的 $z$ 得加权律下的 (1)，且指数增益不依赖 $\theta$，因它只用单元和谱，端点只付收缩范数。最后在 (2) 取 $\theta$ 充分接近一，仍有一份严格增益，得证。
