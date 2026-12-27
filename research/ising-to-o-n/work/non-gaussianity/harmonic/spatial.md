# 在二荷自己的单位逐点换势并补入另一根磁窗

**研究推导，待复核。** 将[一访小量](dilation.md#一访损失)和[实场补偿](compensation.md)从磁系数平方的单位移到真实二荷单位，并容许格点权任意振荡。现在要补入一根随二荷权改变的磁窗。就算 $b_R/g_R\to0$，也可用这一页的结论。

## 设定

三维最近邻零场单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)使用该温度的周期热力学极限。假设 W，沿[无余二荷](../blocktilt/vanish.md)的可积二荷纪录和共同子列。取[盒主窗](quench.md#结论)，$Y_i=\sqrt{2/\lambda_1}\,s_i$，$Kv=v>0$，$\|v\|=1$，$M=v^\top Y$，$P=I-vv^\top$。置 $f_i=v_i/\sqrt{\lambda_1}$，故 $M=\sqrt2\sum_i f_i s_i$。$F$ 为 $R^3\sqrt{g_R} f_i$ 的宏观极限，在盒内取连续版本，$p_F=G*F$。有
$$
        f_i\asymp 1/(R^3\sqrt{g_R}),\qquad p_F=\lambda F
                        \quad\text{于盒内},\qquad
        \lambda=\lim_R\lambda_1/(R^3g_R)>0 .
$$

在每张图中取任意确定实表 $|u_i|\le1$，表在盒外为零。对实对称无迹色阵 $T$，记
$$
 \begin{aligned}
      D_T(u)&=\frac{1}{R^3 b_R}\sum_i u_i s_i^\top T s_i ,\\
      g_i(u)&=\frac{\alpha u_i p_F(i/R)}{2R^3\sqrt{g_R}},\qquad
           H(u)=\sqrt2\sum_i g_i(u)s_i,\qquad
          m(u)=\langle M_1 H_1(u)\rangle_0 .
 \end{aligned}
$$
特别 $|g_i(u)|\le C f_i$。按 $e^{h n\cdot M}$ 乘原图归一，$n$ 是单位实色向量，记期望为 $\pi_h$，
$$
  a=h^2/2,\qquad \epsilon(a)=1-\log\langle e^{h n\cdot M}\rangle_0/a,
          \qquad
        \pi_h D_T(u)=h^2 c_a(u)\, n^\top T n.
$$
最后的系数由绕 $n$ 的对称性定义，在 $a=0$ 取右极限 $c_0(u)$。$m(u),c_0(u)$ 均用当图数值。定义实二次式
$$
 \boxed{\qquad
   E_T(u)=D_T(u)-2 M^\top T H(u)
                             +(2m(u)-c_0(u))M^\top T M .
      \qquad}                                                       \tag{1}
$$

## 结论

第一，$h\to\infty,\ \epsilon(a)\to0$ 时，在所有上述 $u$ 上一致有
$$
   \boxed{\quad
         0\le c_0(\mathbf1)-c_a(\mathbf1)
              =\sup_{|u_i|\le1}|c_0(u)-c_a(u)|
              =o(\sqrt{\epsilon(a)}) .
       \quad}                                                       \tag{2}
$$
第二，任意 $h\to\infty,\ s\downarrow0$，对任意固定 $C$ 和 $\|T\|_{\rm op}\le C$，
$$
  \boxed{\qquad \log\pi_h e^{s E_T(u)}
                 \le o\big(a(\epsilon(a)+s^2)\big)+O(s).
         \qquad}                                                    \tag{3}
$$
该式对 $u,n,T$ 一致，也允许固定个数这种补偿的和。

第三，[实场补偿 (1)–(2)](compensation.md#设定和结论)的结论适用于下列权重。沿用该页的 $s,\eta/s\to l,B,J_l(B)$，$\xi$ 为独立标准高斯表，$\mathcal A$ 为作用在位置与颜色上的任意确定实算子，算子范数一致有界。记 $E$ 为上面固定个数的补偿之和，总权为
$$
 \exp\left\{
    \tfrac12 M^\top(I+s^2 B)M+sE+
          \sqrt s\,\xi:\mathcal A(PY)
                  -\tfrac s2\|\mathcal A(PY)\|^2\right\} .
                                                                    \tag{4}
$$
即配分乘 $s^N$ 依概率趋于 $J_l(B)$，有限时还在纯噪声一次平均收敛。该有限区间内，任意再乘 $p(sM)e^{t s E'}$，$p$ 是固定多项式，$E'$ 是另一组补偿，$t$ 固定，极限只须在定义 $J_l(B)$ 的积分中再乘 $p(z)$。

例如 $\|\mathcal A(PY)\|^2=\sum_i (PY)_i^\top Q_i (PY)_i$，每点 $Q_i$ 可为任意一致有界的半正定色阵。它的单点平方部分去掉常数是
$$
         \frac2{\lambda_1}\sum_i s_i^\top
                      (Q_i-\operatorname{tr}(Q_i)I/N)s_i .
$$
这是固定个数上述 $D_T(u)$ 的和，因 $R^3 b_R/\lambda_1$ 有界。故 (4) 可将单点部分用 $sE$ 精确消去，只付主窗与其它磁窗的交叉项。这个版本无须所有格点的最弱色轴一致。

## 任意格点权的零场初值

可以先抽取子列使 $u$ 的格胞常值嵌入弱收敛到 $U$。在零场，$D_T(u)$ 与任意固定组磁窗的联合极限，按[无余项](../blocktilt/vanish.md)为
$$
             \frac\alpha2\int U\,{:}X^\top T X{:}.
$$
$H(u)$ 则为磁场测试 $X(\alpha U p_F/2)$。两项都可用固定测试逼近，含所有固定阶矩。确实磁二点和二荷二点在格胞嵌入后，去掉离对角距离小于 $r$ 部分的算子范数误差至多 $C r^{3-\rho}$、$C r^{3-2\rho}$，使用可积纪录 $1<\rho<3/2$，在 $R\to\infty$ 的上极限取界即可。余下核按离对角极限在平方范数收敛，故极限算子紧。由此可在二阶平均改用逼近 $U$ 的固定光滑窗，$H(u)$ 处还乘连续有界的 $p_F$。再用磁矩及[二荷指数界](../radiallaw/charge.md#结论)得到高阶和统一的小指数矩；带号测试先拆为两份非负测试。

因此 $c_0(u)-m(u)\to0$，并且两项都趋于 $\alpha\int U p_F^2/2$。下文的混合二阶展开也是沿任意此类子列计算，因而其误差可在全部 $u$ 上一致使用。

## 用常数二荷窗传一访

取 $u_i=1$，这时 $H$ 的极限是 $(\alpha\lambda/2)X(F)$，$c_0(\mathbf1)\to\alpha\lambda/2$。在[幂平均的一访证明](dilation.md#一访损失)中用 $D_T(\mathbf1)$ 替代那里的二荷。零场展开 (4) 仍成立，$c$ 换成 $\alpha\lambda/2$，因为极限二次式没有主模和其余磁模式的交叉项。

说明这里仍有该证明所用的初始 $O(\sqrt\epsilon)$ 界。用[桥亲和度](../plateau/affinity.md#两个实场)的 $1-\mu\le2\epsilon$，在[实际二荷单位的一访](../continuation/space/pole.md#一访的损失)取 $v_i=1/(R^3 b_R)$，得到
$$
   0\le c_0(\mathbf1)-c_a(\mathbf1)
              \le C\left(\int S^2\,d\Pi\right)^{1/2}\sqrt\epsilon ,
           \qquad S=\sum_i T_i/(R^3 b_R).
$$
这里 $\Pi$ 为初图的一条主窗桥，$T_i$ 为实际时间。其二阶矩由该处 (3) 在零点的一次系数给出，因横向二荷乘未归一磁配分的各系数非负，而所需的零场混合矩已有界。不需普通磁核在 $b_R$ 单位的谱和。逐点一访的交错根凸性不随权变化，故可逐步沿用[两轴的幂平均 (1)](dilation.md#两轴与一个幂平均)至该页 (3)，得 (2) 对常数窗的小量。每点 $c_0-c_a$ 的对应系数都非负，故取任意有号表的上确界恰为该常数窗的值。

## 小势下同时改变磁窗

先取 $0\le u\le1$，略去 $u$ 参数。假设 $h\to\infty,\ \epsilon\to0$，令 $\sigma=\max(\sqrt\epsilon,s)$。要证明对每个固定 $t\in\mathbb R$，
$$
    \log\pi_h\exp\{t\sigma R_T\}=o(a\sigma^2),\qquad
      R_T=D_T-\pi_h D_T-2h(Tn)\cdot(H-\pi_h H).
                                                                    \tag{5}
$$
先取 $T=I-Nbb^\top$，$|b|=1$，$t\ge0$。令 $w=t\sigma$，在零场图乘 $e^{wD_T}$ 后归一为 $\nu_w$。对单位 $n$ 记
$$
          J_n=n\cdot M-2w (Tn)\cdot H,\qquad
          \Delta_n(l)=l^2\nu_w J_n^2/2-\log\nu_w e^{l J_n}.
$$
那么
$$
 \begin{aligned}
       \log\langle e^{wD_T}\rangle_0 &=O(w^2),\\
       \nu_w J_n^2
          &=1+2w(c_0-2m)n^\top T n+o(w^2).
 \end{aligned}                                                       \tag{6}
$$
确实一次项由真实混合矩给出。二次项只须用上一节的高斯极限。令 $V$ 为一轴 $H$ 的极限方差。来自两次 $D_T$、一次 $D_T$ 与一次磁窗改变、两次磁窗改变的三项，分别为 $4V |Tn|^2,-8V|Tn|^2,4V |Tn|^2$。这是在高斯空间取 $X(F)$ 后沿 $n$ 方向平移，其二次式的一阶变化为 $2(Tn)\cdot X(\alpha U p_F/2)$。余项由小指数矩及两磁窗的次高斯界控制。

在场 $l n\cdot M$ 下记期望为 $\pi_l$。有
$$
          |\pi_l H-lmn|\le C l\,\epsilon(l^2/2)\qquad(l>0).
$$
因为 $|g_i|\le C f_i$，单点磁响应由初图线性值上控，按 $f_i$ 的总差为 $l(1-\mu)$，见[原图实场](unseen.md#原图实场)。用 $\pi_l$ 对 $wD_T-2w l(Tn)\cdot H$ 作 Jensen，结合 (2)、(6)，在 $h\le l\le2h$ 一致得
$$
                 \Delta_n(l)\le(l^2/2)\epsilon(l^2/2)+o(a\sigma^2).
                                                                    \tag{7}
$$
这里 $\epsilon(l^2/2)\le4\epsilon(a)$。

转到任意弱方向。写 $n=n_1 e+n_2 b$，$e\perp b$。强轴 $J_e$ 用非负窗 $f-2w g$，弱轴 $J_b$ 用 $f+2w(N-1)g$。后一个窗逐点不超过前一个的两倍，且均非负。故 $\nu_w$ 下两读数 $J_e,J_b/2$ 满足[两轴比较](dilation.md#两轴与一个幂平均)的条件，由[实锥](../../continuity/cone-source.md#实铁磁图)及单点势只压低 $b$ 轴。取 $L=(n_1^2+4n_2^2)^{1/2}\in[1,2]$，得到
$$
                \Delta_n(h)\ge-C\Delta_e(Lh)
                                  \ge-C_1 a\sigma^2-o(a\sigma^2),
$$
$C_1$ 不依赖固定 $t$。按定义展开，
$$
          \log\pi_h e^{t\sigma R_T}
                 =a\epsilon(a)-\Delta_n(h)+o(a\sigma^2).
$$
于是同[中等偏差的凸性](dilation.md#补偿后的中等偏差)，除以 $a\sigma^2$ 后的非负凸函数在每个固定正数都有相同的上极限界，故在整个正半轴趋零。将任意无迹阵分解为 $I-Nbb^\top$ 的非负组合，再拆分 $u$ 正负两侧，得到 (5)。

## 从移动磁窗回到真实作用

写 $M'=M-h n$，$H'=H-m h n$。把 (1) 展开，有
$$
 \begin{aligned}
        E_T={}&R_T+(c_a-c_0)h^2 n^\top T n
                      -2h(Tn)\cdot(\pi_h H-m h n)\\
              &+2(m-c_0)h(Tn)\cdot M'
                 -2(M')^\top T H'+(2m-c_0)(M')^\top T M' .
 \end{aligned}
$$
两份磁窗的中心读数有统一的小正平方指数矩。这由[中心单腿的算子范数界](half.md#由同点-wick-消去到-1)给出，将 $g_i$ 换到 $Y$ 的单位后逐项受 $C v_i$ 控制。$M',H'$ 的均值至多 $C h\epsilon$。因此第二行乘固定倍 $s$ 后的对数指数费用至多
$$
 C\left[s(1+h^2\epsilon^2)+s h^2\epsilon+
                                      s^2 h^2(m-c_0)^2\right] .
$$
与 (2)、(5) 一起用 Hölder 给出 (3)。若 $\epsilon$ 有正下界，对二荷项用 Hölder，取其指数为 $c_1/s$，$c_1$ 足够小，由零场二荷指数矩付 $O(s)$。磁指数的共轭次数为 $1+O(s)$，由单轴对数配分的均值导数至多为场强，额外付 $O(s h^2)$。两份磁二次项仍可用上述中心单腿，因而整个费用至多 $O(s(1+a))$，也符合 (3)。

## 实场配分

在[完整磁积分](compensation.md#完整的磁积分)使用 (3)。固定辅助 $h n=z/s$ 时，若 $z\ne0$，则 $\epsilon(a)\le a d/2=O_z(s^2)$，两种符号的 (3) 说明 $e^{sE}$ 在二阶平均趋一，因指数函数在零的两侧同时取等。$z=0$ 直接用初图矩。实信号的匹配报告在固定 $z$ 下的密度仍趋一于纯噪声二阶。确实用原信号 $\sqrt s\,P Y$ 加独立噪声并把精度乘上 $\|\mathcal A\|_{\rm op}^2$，已有该结论，所需报告只是这份报告的线性降噪。尾部对噪声积分时似然仍积分为一，故同页的根亏损弦界和 (3) 给出相同的可积支配。这样得到 (4) 的各项结论。
