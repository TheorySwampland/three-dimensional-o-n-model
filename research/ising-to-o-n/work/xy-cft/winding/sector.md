# 增长白报告中扣去首谐波的整个硬角预测

**条件原格定理，研究推导待复核。** 三维最近邻零场自由 XY，$\beta_\chi$，假设 W、H。用[外壁自由角](stellar.md)的 $s,R,P,\theta_*,Y,t_i,t,\Delta,\nu,\theta$。即在 $Q_s$ 内每点读强度至多 $t/\chi_s$ 的独立双色高斯，$\partial Q_R$ 全锁为一枚自由角，$R\ge C_0s$。记
$$
    S=t(1+t)^\theta,\qquad
    h_1=a_R/a_s,\qquad h_2=b_R/b_s,\qquad \tau_j=\tau_j(2s,R),
           \qquad V_j=E_P|E_P[z_*^j\mid Y]|^2.
$$

## 结论

$$
 \boxed{\qquad
       V_1\le C S\,\tau_1 h_1,\qquad
          \sum_{j\ge2} V_j\le C S^2\,\tau_2 h_2 .
         \qquad}                                                     \tag{1}
$$
$C$ 与剂量、比例和格距无关。于是
$$
                 I_P(e^{2\mathrm i\theta_*}:Y)
                               \le 2\sum_{j\ge2} V_j .
$$
确实二次散度只用非零偶谐波。对整角给定报告后的真实密度，去掉常数和正负一次谐波后，剩余平方积分的期望恰为 (1) 第二项左边的两倍。所有上界允许再对 $Y$ 私有降级，包括任意有号线性磁报告，只要信号矩阵的算子范数至多 $\sqrt{t/\chi_s}$ 且噪声标准独立。后者可由满精度整表线性压缩后补噪得到。

## 用方向导数读真实后验

取固定 $k=1,2,3$。令 $c_i=\sqrt{t_i/\chi_s}$，$f(y)=E_P[\bar z_*^k\mid Y=y]$。在每个有限实验上，这是光滑有界函数，按有场均值求导，固定阶导数有界，界可依赖实验。以[同号方向导数 (3)](polar.md#白报告)计算
$$
           V_k=E_P[z_*^k f(Y)] .
$$
在原模型后验 $P_y$ 下有
$$
       D_{i_1}\cdots D_{i_k} f(y)
          =\Big(\prod_{\alpha=1}^k c_{i_\alpha}\Big)
               \kappa_{P_y}(\bar z_*^k,z_{i_1},\ldots,z_{i_k}) .   \tag{2}
$$
这是有限维配分函数的混合对数导数，复方向按多线性展开。因为报告只读 $Q_s$，可将第一项换成 $H=E_P[\bar z_*^k\mid s_{Q_{2s}}]$。$H$ 只读 $\partial Q_{2s}$，模至多 $\tau_k$。

令
$$
 \begin{split}
 r&=\left\lfloor s/(1+t)^{1/(3-2\nu)}\right\rfloor\vee1,\\
 d_\alpha&=\max\big(1,\min(s,\min_{\beta\ne\alpha}
                                |i_\alpha-i_\beta|_\infty)\big).
 \end{split}
$$
对每份余振幅 $p$ 的实际数据律 $Q_p$，都有
$$
 E_{Q_p}\left|\kappa_{P_Y}(H,z_{i_1},\ldots,z_{i_k})\right|
                  \le C_k\tau_k\prod_\alpha a_{\min(r,d_\alpha)} . \tag{3}
$$
确实将累积量按集合划分展开，每个块只用一个固定阶条件矩。按[普通桥后的错配 (5)](stellar.md#保留一条普通桥的错配)的验证，$Q_p$ 满足[错配条件](../witten/mismatch.md#实际资料)，所需输入只看 $p_i\in[0,1]$ 及边强乘 $p_i p_j$，不看它来自几条路径。给 $d_\alpha\ge8$ 的每个目标半径 $\lfloor \min(r,d_\alpha)/4\rfloor\vee1$ 的小盒，若 $r$ 有界则 (3) 直接成立。各盒不交，$H$ 在它们之外。任一块中 $d_\alpha<8$ 的因子仅作模至多一的外权，也包括重合点。应用[错配多端 (2)](../witten/mismatch.md#结论)与[外权 (5)](../witten/lattice.md#外权与高矩)，分块取 Hölder 即得 (3)。

## 同号总质量与位置和

记 $M(\mathbf i)=E_P[z_*^k \bar z_{i_1}\cdots\bar z_{i_k}]$。给定星角全正后就是正场下的同号腿磁矩，取共轭不改变其值。按[先抽接场端 (2)](axial.md#一次选出所需的接场端)，有
$$
       M(\mathbf i)\le C_k a_s^k L_k
                        \prod_\alpha (s/d_\alpha)^\nu,\qquad
      (L_1,L_2,L_3)=(h_1,h_2,h_1 h_2).
$$
对三腿的加强只须先抽两条接场路，剩余一腿仍须接场，由 Ginibre 恢复后最多为 $C a_R$。

按 (2)、(3) 和[导数测度的总质量 (1)](polar.md#恒等式)，再用正规变化，
$$
 \begin{aligned}
 V_k&\le C_k \tau_k(t/\chi_s)^k
                  \sum_{\mathbf i\in Q_s^k} M(\mathbf i)
                             \prod_\alpha a_{\min(r,d_\alpha)}\\
    &\le C_k \tau_k L_k
                  (t a_r/a_s)^k
        \frac1{s^{3k}}\sum_{\mathbf i\in Q_s^k}
                                      \prod_\alpha(s/d_\alpha)^{2\nu}\\
    &\le C_k \tau_k L_k S^k .
 \end{aligned}                                                       \tag{4}
$$
位置平均仍用[最近距离积分](axial.md#整个角频尾)，$4\nu<3$。每个所选端点的强度出现两次平方根，一次来自同号插入的抽路，一次来自后验导数。

## 一致求和

若 $t\le1$，由[逐壁角频尾 (1)](axial.md#结论)的证明，$\|\Pi_{\ge2} k_+\|_4\le C t h_2$，因为级数从二阶起，$k_+$ 是全正壁下的白报告密度。无条件报告密度为 $K_0=\Pi_0 k_+$。由星角均匀、旋转对称及 Parseval，
$$
                2\sum_{j\ge2}V_j
                   =\int |\Pi_{\ge2} k_+|^2/K_0\,d\gamma
                   \le C t^2 h_2^2 .
$$
最后一步用同文的负矩。由[接线下界](../channel/mesoscopic.md#接线的二次谐波)，$h_2\le C\tau_2$。

现设 $t\ge1$。由[谐波比值](../../os/terminal.md#两个方向的比较)与[小接线](../smoothing/pin.md)，有
$$
          \tau_j\le \tau_2\tau_1^{j-2}\quad(j\ge2),\qquad
          \tau_1\le\min(1/2,C(s/R)^\alpha),\quad\alpha>1/2.
$$
对 $j\ge4$ 用[只抽一条路 (1)](stellar.md#结论)，得到
$$
              \sum_{j\ge4}V_j\le C S \tau_2 \tau_1^2 h_1
                                      \le C S^2 \tau_2 h_2.
$$
第二步用 $2\alpha+\Delta>D_2$ 和正规变化。对 $j=3$，若 $S h_1\tau_1\le1$，直接用 (4) 即得。否则 $S^2 h_2\ge c$，因为 $2(\alpha+\Delta)>D_2$。由 $|H|\le\tau_3$，$V_3\le\tau_3^2\le\tau_2$ 也给同一估计。加上 (4) 的前两项即得 (1)。

## 亏损扰动的多项式剂量

用[硬端指数亏损](../witten/bias.md)的 $j=1$ 或 $2$，$\lambda_j<d_j$，$d_1=\Delta,d_2=D_2$。取该文的 $R=B_n s$，$A_n=\tau_j(s,R)=B_n^{-\lambda_j+o(1)}$，此处写出两个半径以免与前面的缩记混淆。在任意固定 $T>0$ 下的 $Q_{\lfloor Ts\rfloor}$ 读整张逐点强度至多 $t_n/\chi_s$ 的白表。对
$$
           0<\eta<\frac{d_j-\lambda_j}{j}
                             \frac{3-2\Delta}{3-\Delta},
               \qquad t_n\le B_n^\eta ,
$$
有某个 $c>0$ 使
$$
         \boxed{\qquad
              \left\| A_n^{-1} E_P[z_*^j\mid Y]\right\|_2
                                         \le B_n^{-c}.
                \qquad}                                              \tag{5}
$$
确实换成固定倍半径后，$\tau_j(2\lfloor Ts\rfloor,R)\le C_T A_n$，见[两侧纪录 (8)](../witten/bias.md#用两侧纪录确定一列)。正规变化给 $h_j\le C_{\epsilon,T}B_n^{-d_j+\epsilon}$，且两种 $\chi$ 的比一致有界。将 (1) 除以 $A_n^2$，取 $\epsilon$ 足够小、$\nu$ 接近 $\Delta$ 即得 (5)。

该扰动在某张实际真壁上仍有固定响应。因此只要在这份表的剂量范围内能证明该真响应有一个固定正比例留在白报告中，就可排除相应的指数亏损。本页取得的是上界，未证明这一保留性质。
