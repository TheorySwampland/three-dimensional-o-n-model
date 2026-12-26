# 各键真实净数的随机符号与逐记录似然下界

研究推导，待复核。续[三个外荷的似然](likelihood.md)。每条键给一个带噪声的方向，符号概率直接由物理净数决定。现在不显示时钟，两个相反外荷的几何平均对真空的似然下界在**每一份符号记录**上成立。另证任意已有对称相位噪声下，单键的绝对净数响应与温度响应双向可比。

## 符号及结论

取有限连通零场铁磁 XY 图，$0<J_e\le B$。对中性整数外荷 $p$ 的一份普通物理流，记净数为 $I$。给定 $I$，独立给出每条键的一个符号 $Y_e=\pm1$，
$$
        \Pr(Y_e=y\mid I)
              =\frac{\exp(\lambda_e y I_e)}
                         {2\cosh(\lambda_e I_e)},\qquad
                   0\le\lambda_e\le1 .
$$
记整张 $Y$ 表的律为 $Q_p$，零参数键等价于不读。可再联合读出任何由这些符号和独立随机数产生的记录。$G_J(p)$ 是该荷的普通归一 Fourier 矩。令 $G_{J,\lambda}(p)$ 表先将净流权乘 $\prod_e\operatorname{sech}(\lambda_e I_e)$、再按同一权的真空配分归一的矩。

对任意中性整数外荷 $p,q$ 及每个 $Y$，
$$
  \boxed{\qquad
    \frac{\sqrt{Q_{p+q}(Y)Q_{p-q}(Y)}}{Q_p(Y)}
       \ \ge\
       \frac{G_J(p)G_{J,\lambda}(q)}
                  {\sqrt{G_J(p+q)G_J(p-q)}} .
    \qquad}                                                        \tag{1}
$$
对进一步取的记录，以密度表示同一不等式，用条件 Cauchy 即可。存在只依赖 $B$ 的 $c,C>0$，逐键取指数时有
$$
 \boxed{\qquad
    G_{J\exp(-C\lambda)}(q)\le G_{J,\lambda}(q)
                             \le G_{J\exp(-c\lambda^2)}(q).
    \qquad}                                                        \tag{2}
$$

特别令 $\alpha=G_{J,\lambda}(q)/G_J(q)$。$Q_q,Q_{-q}$ 相对于 $Q_0$ 的两个密度的乘积逐点不小于 $\alpha^2$，且
$$
 \begin{aligned}
    \tfrac12(Q_q+Q_{-q})&\ge\alpha Q_0,\qquad
      \left\|\tfrac12(Q_q+Q_{-q})-Q_0\right\|_{\rm TV}\le1-\alpha,\\
    D(Q_0\Vert Q_q)&\le-\log\alpha .
 \end{aligned}                                                      \tag{3}
$$
熵界用了 $Y\mapsto-Y$ 的对称性。以[实心子层 (1)](onset.md#结论)作例，在起始图的指定层 $D$ 取统一 $\lambda_e=C^{-1}\log(s_+/s)$，其余不读，则 $1-\alpha\le C'R^{-\lambda_*}$，$\lambda_*>0$ 为该文响应幂。对称外荷的似然下界在此层的一切稀有符号事件上仍然成立。

## 每份真实记录

对实数 $x$ 用 Euler 乘积
$$
        \operatorname{sech} x=\prod_{j\ge0}
              \left(1+\frac{x^2}{a_j^2}\right)^{-1},\qquad
                         a_j=\pi(j+1/2).
$$
因而每条边的阻尼是 $e^{-t_e I_e^2}$ 的独立混合，可取
$t_e=\lambda_e^2\sum_j E_{e,j}/a_j^2$，$E_{e,j}$ 是独立标准指数变量。与原桥时钟混合后，每个 $v_e=u_e e^{-t_e}$ 有独立先验，物理有向净数 Bessel 权除以各边 $I_0(J_e)$ 再乘该阻尼，恰是对这些先验积分 $\prod_e v_e^{I_e^2}$ 的结果。

在所给符号记录处，另有实偏移 $h_e=\lambda_e Y_e$。用[任意实偏移 (3)](likelihood.md#任意实偏移与其两侧)于给定的全部 $v$，再对先验积分。[积分未读时钟](likelihood.md#未给时钟的键)的证明仍成立，因为它只需要各边先验独立、给定以后是整数高斯流，并允许任意固定实偏移。特别地，按无源零偏移配分改权后的 $v$ 满足格条件，而有源实偏移配分除以零偏移真空配分随 $v$ 不减。故右侧保留的是 $G_{J,\lambda}(q)$。将 $Q_b(Y)$ 的原始归一常数 $Z_J(0)G_J(b)$ 放回即得 (1)。

## 绝对净数的反向比较

暂用[相位噪声](../erosion/phase.md#有限图上的相位)的一般记号，允许原有物理权乘中心高斯及对称 Poisson 跳的相位特征函数，也允许其逐点极限，只要各净流权非负且所用配分严格正。固定一条真键 $e$，记 $N=I_e$、带噪声归一荷矩 $G(q)$。置
$$
 \begin{aligned}
      b&=J_e\partial_{J_e}\log G(q),\qquad
      E=\mathbb E_q |N|-\mathbb E_0 |N|,\\
      R(t)&=\mathbb E_0\cos(tN)-\mathbb E_q\cos(tN)\ge0,\\
      r(t)&=R(t)/\mathbb E_0\cos(tN).
 \end{aligned}
$$
偏导不改变已有噪声。对称角噪声是概率混合，改变一条键的角偏移，逐样本配分比至少 $e^{-2B}$，故 $R\le r\le e^{2B}R$。有
$$
                         c_B b\le E\le C_B b .                     \tag{4}
$$
上界见[单键绝对净数 (3)](../erosion/phase.md#有限图上的相位)。为证下界，记 $J=J_e$，Bessel 微分给
$$
          b=E+\mathbb E_q h_{|N|}-\mathbb E_0 h_{|N|},\qquad
                 h_n=J I_{n+1}(J)/I_n(J) .
$$
$h_n$ 非负递减至零，且 $h_0\le B$。用 Bessel 序列的对数凹及级数上的 $I_{n+1}/I_n\le J/(2n+2)$ 即可。对任意 $m$，部分 Fourier 和 $h_0+2\sum_{n=1}^m h_n\cos(nt)$ 由求和分部至多为 $B/|\sin(t/2)|$ 的绝对值界。将其乘 $R(t)$ 积分再送 $m\to\infty$，由非负性
$$
       \big|\mathbb E_q h_{|N|}-\mathbb E_0 h_{|N|}\big|
          \le C_B\int_{-\pi}^{\pi}\frac{R(t)}{1-\cos t}
                                           \frac{dt}{2\pi}=C_B E.
$$
最后一步用整数绝对值的 Fourier 公式。这证明反向。对极限噪声，所有量都可先对有限噪声计算，再由固定有限图各阶矩的支配收敛得到。

## 小角区间支付的比例

任意 $0<l\le1$ 满足
$$
         \int_0^l \frac{R(t)}{t^2}\,dt\ge c_B l E .                 \tag{5}
$$
记
$$
     S=\int_0^l r(t)t^{-2}\,dt,\qquad
                   U=\sup_{0\le t\le\pi}\frac{r(t)}{(l+t)^2}.
$$
由[归一极化 (2)](../interface/twist.md#归一化的极化)在单条键上使用，有
$$
                 |r(t)-r(s)|\le C_B\sqrt{r(t+s)r(t-s)}.
$$
$r$ 是偶的周期函数，因此对任何实 $t$ 有 $r(t)\le U(l+|t|)^2$。当 $0\le t\le l$ 时，对 $s\in[l/4,l/2]$ 平均。$r(s)$ 和 $r(t-s)$ 的平均至多 $C l S$，所以
$$
             \sup_{[0,l]}r\le C l S + C_B l\sqrt{U l S}.
$$
再选 $h\in[l/2,l]$ 使 $r(h)\le C l S$。任意 $l<t\le\pi$，每次把 $t$ 减去 $h$，直至落入 $[0,l]$。每一步付 $C_B(l+2t)\sqrt{U l S}$，步数至多 $2t/l$。两部分合并，除以 $(l+t)^2$ 再取上确界，
$$
                         U\le C_B S/l+C_B\sqrt{U S/l}.
$$
因而 $U\le C'_B S/l$。对 $[l,\pi]$ 积分 $r(t)/t^2$，上界至多 $4\pi U$，加上 $S$ 便得 (5)。

## 阻尼与调温

单边参数 $0<l\le1$，有
$$
      \partial_l\log\cosh(ln)
       =n\tanh(ln)=\int_{\mathbb R}(1-\cos(nt))K_l(t)\,dt,\qquad
      K_l(t)=\frac1{l^2}\sum_{j\ge0} a_j e^{-a_j |t|/l}.
$$
逐项使用 $\int_{\mathbb R}(1-\cos(nt))a e^{-a|t|}dt=2n^2/(a^2+n^2)$ 即可。核满足
$$
        0\le K_l(t)\le C/t^2,\qquad
             K_l(t)\ge c/t^2\quad(0<|t|\le l).
$$
由等比级数及其一阶导数直接得到。将参数从零积到各 $\lambda_e$，可见整份阻尼属于上文允许的对称 Poisson 相位跳的极限。确实截去频率变量 $|t|$ 接近零和趋于无穷的两端，再以有限原子正测度逼近即可。

以当前图包含全部阻尼计算 $R,b$。对本边的参数 $l=\lambda_e$ 微分，利用 (4)、(5)，得到一致于其它边参数的
$$
         c_B l\, J_e\partial_{J_e}\log G_{J,\lambda}(q)
           \le -\partial_{\lambda_e}\log G_{J,\lambda}(q)
           \le C_B J_e\partial_{J_e}\log G_{J,\lambda}(q).           \tag{6}
$$
因为中项恰是 $\int_{\mathbb R} R(t)K_l(t)\,dt$，全线上的 $t^{-2}$ 积分与 (4) 的周期核积分只差常数。最后在一条边上将 $l$ 从零增至目标值，同时将 $J_e$ 从 $J_e e^{-C_B\lambda_e}$ 按对数速度 $C_B$ 恢复，或从 $J_e e^{-c_B\lambda_e^2/2}$ 按对数速度 $c_B l$ 恢复。前一种荷矩不减，后一种不增。各边依次作此操作即得 (2)。
