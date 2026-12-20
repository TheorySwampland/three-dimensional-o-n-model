# 在逐点核之间补入高斯转移

## 一　两种场转移

沿用[共同逐点核](common.md)，取相同的 $C=H/2+D\succ I_d$，例如 $D=cI_d,\ c>3$。用 $\tau=\mathcal N(0,\beta C)$ 为场参考律，置
$$
     F(x,h)=e^{x\cdot h-b},\qquad
     b=\tfrac\beta2\sum_i D_{ii}^{\rm sc},\qquad
     \widehat K=F^*F=e^{-2b}K,\qquad
     K(h,k)=\prod_i\Phi_N(h_i+k_i).
$$
取 $G(h,k)d\tau(k)$ 为从 $h$ 出发的高斯转移
$$
      k=C^{-1}h+\xi,\qquad \xi\sim\mathcal N(0,\beta(C-C^{-1})) .
$$
这是关于 $\tau$ 对称的 Mehler 核，联合高斯的非对角协方差为 $\beta I_d$。它有正核平方根，只要将相关矩阵 $C^{-1}$ 改为 $C^{-1/2}$，再按保持 $\tau$ 选择独立噪声的协方差即可。直接积分给
$$
 \boxed{\quad T=F G F^*,\qquad
   \log G(h,k)=\mathrm{const}+h\cdot M k
      -\tfrac12(h\cdot C^{-1}M h+k\cdot C^{-1}M k),\qquad
                       M=[\beta(C^2-I_d)]^{-1}. \quad}                \tag{1}
$$
$T$ 的一次转移现在经过两张场，它们恰是[原来的两份观测 (2)](common.md#一增加两份私有噪声)。可从 (1) 中将初始联合高斯按 $e^{x\cdot h+y\cdot k}$ 倾斜验证。

距中心 $j-1$ 和 $j$ 的实层之间，先后两张场的边缘记为 $\mu_j=P_j^-,\ \nu_j=P_j^+$。将实层积分后，真实序列从近到远的次序是
$$
       \cdots\ \xrightarrow{\ \widehat K\ }\ \mu_j\
             \xrightarrow{\ G\ }\ \nu_j\
             \xrightarrow{\ \widehat K\ }\ \mu_{j+1}\
             \xrightarrow{\ G\ }\ \nu_{j+1}\ \cdots .
$$
这两种核共同作用在同一个场空间，$\widehat K$ 是逐点核，$G$ 在配平差中等价于标准高斯核 $e^{-|M^{1/2}(h-k)|^2/2}$。

## 二　代价的归一化

沿用[真实层边缘](action.md)的 $\Phi$, $S$, $\lambda=\|T\|$ 以及 $a_j,R_j,\Delta_j,V_0$。对核 $B=F,G,\widehat K$ 记
$$
  C_B(\rho,\zeta)=\tfrac12[D(\rho\Vert\mathrm{ref}_1)
                  +D(\zeta\Vert\mathrm{ref}_2)]+\Phi_B(\rho,\zeta)+c_B,
 \quad
  c_F=\tfrac12\log\lambda,\quad c_G=0,\quad c_{\widehat K}=\log\lambda .
$$
各自参考律按变量为实层或场取 $\sigma$ 或 $\tau$，反向通过 $F$ 时相应交换。对 $B=G,\widehat K$ 记 $V_B(\rho)=C_B(\rho,\rho)$，并定义
$$
       W(\rho)=V_{\widehat K}(\rho)+V_G(\rho).
$$
$V_{\widehat K}$ 中用 $\lambda$，不另取 $\widehat K$ 的算子范数。

在有限柱中出现的场边缘都是有界移位的高斯混合，有限二阶矩及有限相对熵。固定两侧边缘时 (1) 的二次对数在所有耦合上一致可积，交叉项可用两边固定二阶矩的尾部和 Cauchy 处理。因而[拼接变分](action.md#二固定边缘后的精确极小)按上述代价适用。特别有
$$
 V_{\widehat K}(\rho)=2\inf_p C_F(p,\rho),\qquad
 C_B(\rho,\zeta)=\tfrac12[V_B(\rho)+V_B(\zeta)]+S_B(\rho,\zeta),
        \qquad S_B(\rho,\zeta)\ge0 .
$$
第一个等式通过补入一个实层得到。对 $\widehat K$ 的非负性用相同分解，对 $G$ 用正核平方根补入高斯中间层。后者给定两端是均值线性、方差固定的高斯，故在涉及的全部边缘上积分的条件相对熵均有限。以下 $S_{\widehat K}=S_K$。

在真实的第 $j$ 个实层转移中，写
$$
 \begin{aligned}
   c_j^-&= C_F(p_{j-1},\mu_j),& c_j^+&=C_F(p_j,\nu_j),\\
   g_j^-&=c_j^--\tfrac12 V_{\widehat K}(\mu_j),&
   g_j^+&=c_j^+-\tfrac12 V_{\widehat K}(\nu_j).
 \end{aligned}
$$
$g_j^\pm\ge0$。由真实路径的分段最优性，
$$
 \begin{aligned}
   a_j&=c_j^-+ C_G(\mu_j,\nu_j)+c_j^+\\
       &=\tfrac12[W(\mu_j)+W(\nu_j)]+g_j^-+g_j^++S_G(\mu_j,\nu_j),\\
   S_K(\nu_{j-1},\mu_j)&=g_{j-1}^++g_j^- \qquad (j\ge2).
 \end{aligned}                                                       \tag{2}
$$

## 三　两种相邻代价和两种跨步代价

**定理。** 置 $t_j=S_G(\mu_j,\nu_j)$、$u_j=S_K(\nu_{j-1},\mu_j)$。有
$$
 \boxed{\begin{aligned}
     W(\mu_j),W(\nu_j)&\ge R_{j-1} &&(2\le j\le L),\\
     t_j+g_j^-+g_j^+&\le\Delta_j &&(2\le j\le L),\\
     u_j&\le \Delta_{j-1}+\Delta_j &&(3\le j\le L),\\
     S_K(\nu_{j-1},\mu_{j+1})
       &\ge R_{j-1}-V_0+u_j+t_j+u_{j+1} &&(2\le j<L),\\
     S_G(\mu_j,\nu_{j+1})
       &\ge R_{j-1}-V_0+t_j+u_{j+1}+t_{j+1} &&(2\le j<L).
 \end{aligned}}                                                      \tag{3}
$$
所以若中心交换失败且 $q_L=O(L\log^2 L)$，在[同一批对数尺度](alternate.md#三一个对所有分解都适用的判据)上，两种不同核都必须有大的跨步损失。这个结论同时对每个允许的 $C$ 成立，$C$ 可以依赖于要比较的 $j$。

证明第一行。在相同镜像位置的两份 $\mu_j$ 之间，真实代价为 $2(j-1)R_{j-1}+2c_j^-$。经过的 $\widehat K$ 有 $2j-1$ 次，$G$ 有 $2(j-1)$ 次。把全部场边缘改为 $\mu_j$，故
$$
  2(j-1)W(\mu_j)+V_{\widehat K}(\mu_j)
       \ge 2(j-1)R_{j-1}+2c_j^-.
$$
用 $g_j^-\ge0$ 即得 $W(\mu_j)$ 下界。将切口再向外移一个 $G$，以同一比较得
$$
 (2j-1)W(\nu_j)+V_G(\nu_j)
    \ge 2(j-1)R_{j-1}+2c_j^-+2C_G(\mu_j,\nu_j).
$$
右侧最后两项至少为 $W(\mu_j)+V_G(\nu_j)$，故也有 $W(\nu_j)$ 下界。由 (2) 即得随后两行。

最后两行分别删去一侧序列中的 $\mu_j,\nu_j$ 或 $\nu_j,\mu_{j+1}$，将三次场转移换为一次，且在中心补一次 $p_0$ 到 $p_0$ 的原实层转移。两处改变都可在原链上拼接，总长不变。删去的两份场边缘分别贡献其 $W$ 的一半，保留的两端各项相消，故这两行中的 $R_{j-1}$ 实际可分别换成
$$
  \tfrac12[W(\mu_j)+W(\nu_j)],\qquad
  \tfrac12[W(\nu_j)+W(\mu_{j+1})].
$$
由第一行和 $R_j\ge R_{j-1}$ 得 (3)。

## 四　一份可直接比较的观测

以 $\mathcal G\rho$ 表示 $\rho$ 再经过一次 $G$ 转移的分布。由 (1) 和[给单层加噪声](gaussian.md#结论)，
$$
 D(\mathcal G\mu_j\Vert\mathcal G\nu_j)\le2t_j,\qquad
 \inf_{\gamma\in\mathcal C(\mathcal G\mu_j,\mathcal G\nu_j)}
       \int |[\beta(C-C^{-1})]^{-1/2}(u-v)|^2\,d\gamma
        \le4 t_j .                                                   \tag{4}
$$
第一式亦可交换方向。事实上对 $M^{1/2}h$ 加标准高斯再乘 $C^{-1}M^{-1/2}$ 即产生 $\mathcal G$。这里的场无界，可先把 $\mu_j,\nu_j$ 截到大球再归一化。相应 $\Phi$ 收敛的下界用弱紧和熵下半连续性，上界把原耦合两侧落在球外的样本分别独立重抽为截断律，互信息不增，二阶矩收敛控制核对数。故 (4) 可由紧支版取极限。

按 (1) 给 $\mu_j,\nu_j$ 进行这一转移，得到同一对真实层 $X,Y$ 的两份观测
$$
     \beta(X+C^{-1}Y)+\xi,\qquad
     \beta(C^{-1}X+Y)+\xi',\qquad
             \xi,\xi'\ \sim\ \mathcal N(0,\beta C).
$$
噪声可在各式中分别独立抽取。由 (3)，(4) 右侧分别不超过 $2\Delta_j$ 和 $4\Delta_j$。这里的一次高斯转移很重要，(4) 没有直接控制原 $\mu_j,\nu_j$ 的平方输运。原两份场之间的 $S_G$ 由 (3) 控制，但把它换成逐点核的 $S_K$，或利用 (3) 的两种相邻比较来上界任一跨步比较，仍有缺口。
