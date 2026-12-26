# 点单极可见质量的热测度与低能谱权

**研究推导，待复核。** 取[连续点词](../current/unique.md#结论)的固定处方。用 $\sigma\in\{-,+\}$ 表质量 $t$ 的两个指定端，$b\ne0$。以 $S_{b,t\sigma}(R)$ 表一对定标点荷 $b,-b$ 的轴向二点，物理距离 $R>0$。写
$$
      S_{b,t\sigma}(R)=\int_{[0,\infty)}e^{-R E}\,d\nu_{b,t\sigma}(E),
   \qquad m_b(t\sigma)=-\lim_{R\to\infty}R^{-1}\log S_{b,t\sigma}(R).
$$
正谱测度不先固定正传播的因子。可以先将两个端点各向正时间移 $u>0$，用该向量的谱乘 $e^{2u E}$ 得到同一局部有限测度。$m_b$ 是其支撑下端。[点示性定理](../current/visible.md#点词与谱底)还给它是整个相应扇区的谱底。以下估计只用第一种定义。

## 两个不同的右极限

各紧段上这两个 $m_b$ 一致有限、非负，并满足
$$
 \begin{aligned}
      m_b(s-)\ge m_b(s+)&\ge m_b(t-)\ge m_b(t+)
                                              &&(s<t),\\
      m_b(t-)&=\lim_{s\uparrow t}m_b(s\pm),\\
      m_b(t+)&\ge m_b(t\!+\!0):=\lim_{s\downarrow t}m_b(s\pm).
 \end{aligned}                                                       \tag{1}
$$
$t+$ 先在固定位置取右侧点词极限，$t\!+\!0$ 先在每个较大质量把距离送到无穷。第二行是等式。最末的等号尚需排除低能谱权消失。

事实上 $\log S_b(R)$ 关于 $R$ 凸，故
$$
      m_b=\inf_{R>0}\frac{\log S_b(R)-\log S_b(2R)}{R}.
$$
每个固定 $R$ 的两点值在质量紧段上一致有正下界和有限上界，给有限性。[质量序](dose.md#热场的随机序)使 $S_b(R)$ 对质量不减，故 $m_b$ 不增。这里对单个二点应用序，不需要其距离割线也有质量序。在一个固定端的普通质量逼近中，先在上式取固定 $R$，再取下确界，给谱底的上半连续性。由单调性即得 (1)。

记 $t_{b,0}$ 为从此往上 $m_b=0$ 的开半轴的左端，$t_{b,\rm ord}$ 是从此往上平台 $a_b^2$ 严格正的相应端点。用[有隙窗的质量下界](../mass/tension.md#深-higgs-窗)、[校准区](../diagonal/crossover.md#选共同连续子列)内的同一参考下界和[有序侧的共同门槛](../match/phase.md#点荷的有序判据)，
$$
     t_e^\diamond-4\kappa\,5^{-2K}\ \le\ t_{b,0}\
                   \le t_{b,\rm ord}\le t_0<\infty .
$$
这里第一项取共同参考电荷满足深窗输入。因[谱加法](../mass/addition.md#结论)和[平台子群](../match/phase.md#点荷的有序判据)，两类门槛各自满足 $t_{nb,*}\le t_{b,*}$，$n\ne0$ 为整数。对 $m_b(t+)>0$ 有
$$
                 S_{b,t+}(R)\le C e^{-m_b(t+)(R-1)}\quad(R\ge1).
$$
若同一点的 $a_b(t+)>0$，则 $m_b(t+)=0$。未由 $m_b=0$ 推出正平台。

## 作为正测度的热响应

令 $\mu_b=-d m_b$，用质量轴上不增函数的分布导数。普通点取任一相同版本，跳点取哪一端不改变测度。写
$$
       \mu_{b,R}=\frac1R\,d_t\log S_{b,t+}(R).
$$
则在任何实紧段内部，对紧支连续测试有
$$
  \boxed{\qquad
         \mu_{b,R}\ \longrightarrow\ \mu_b,\qquad
         \mu_b\{t\}=m_b(t-)-m_b(t\!+\!0).
       \qquad}                                                      \tag{2}
$$
确实在紧段内 $R\ge1$ 有 $C^{-1}e^{-C R}\le S_{b,t\sigma}(R)\le C$，前一界由固定两个距离的二点下界及对数凸性。故 $R^{-1}\log S$ 有一致有界变差，分布积分分部和支配收敛给 (2)。在每个固定 $R$，
$$
       \mu_{b,R}\ge R^{-1}\left(\int D_{t,q_R}\right)dt,\qquad
       \mu_{b,R}\{t\}=\frac1R
             \log\frac{S_{b,t+}(R)}{S_{b,t-}(R)} .
$$
第一式按[局部正响应](dose.md#结论)逐枚热窗与齐次小增量比较，再取递增盒，和[平台热测度](plateau.md#振幅的导数测度)相同。于是每个固定 $R$ 的全空间热响应对几乎每个 $t$ 有限。取 $R\to\infty$ 后，原子满足
$$
        \mu_b\{t\}=\lim_{R\to\infty}\mu_{b,R}\{t\}
                         +m_b(t+)-m_b(t\!+\!0).
$$
因此在压强可微点即便每个有限距离都无跳跃，也还须检验最后一项。

## 有隙段内的精确剂量

以下取[有隙校准紧段](sensitivity.md#全空间导数) $I$。此段内无须标出单侧。记 $D_{t,R}=D_{t,q_R}$，则
$$
 \boxed{\qquad
     \mu_b=\lim_{R\to\infty}
             \left(\frac1R\int_{\mathbb R^3}D_{t,R}(x)\,d^3x\right)dt .
 \qquad}                                                            \tag{3}
$$
这是[齐次导数的等式 (1)](sensitivity.md#全空间导数)和 (2)。特别任取 $t<s$，包括可能的谱底跳点，在这个顺序都有
$$
     m_b(t)-m_b(s)
       =\lim_{R\to\infty}\frac1R\int_t^s du
                       \int_{\mathbb R^3}D_{u,R}(x)\,d^3x .
$$
右式为 $\mu_b([t,s))$，因为 (1) 给左连续性。在 $m_b$ 的普通可微点，先按此式在 $[t-\delta,t+\delta]$ 取长传播极限，再除以 $2\delta$ 并令 $\delta\downarrow0$，即得 $-m_b'(t)$。

## 变小的低能谱权

仍取 $t<s$，写 $\delta=s-t$，$D=m_b(t)-m_b(s)$。当 $D>0$，有一致估计
$$
 \boxed{\qquad
       \nu_{b,s}\big([0,m_b(s)+D/2]\big)
              \le C\,(2+\delta^{-1})^C
                       \exp(-c D^{3/2}/\delta).
 \qquad}                                                            \tag{4}
$$
更精确地，当 $D^{3/2}/\delta\ge C_0\log(2+\delta^{-1})$ 时可将前面的因子只取常数。这里不要求任一 $t$ 的边缘有原子。

置 $s'\in[t,s]$。由[横向估计 (4)](transverse.md#归一后的横向尺度)及 $m_b(s')\ge m_b(s)$，在 $R\ge R_0$、$L=DR+\log(2+R)$ 时，取
$$
       W=A(\sqrt{RL}+L),\qquad
       \mathcal T=\{x:\ |x_\perp|_\infty\le W,\
              \operatorname{dist}(x_0,[0,R])\le A L\}.
$$
其中原点取在第一枚点上。$A$ 足够大只依赖 $I,b$，则
$$
   S_{b,s'}(R)\int_{\mathcal T^c}D_{s',R}
               \le C R^{-3} e^{-m_b(t)R}.
$$
确实尾指数至少付出 $DR+5\log(2+R)$，吸收了两端可能的谱底差。$L\le CR$，故 $|\mathcal T|\le C R^2 L$。另一方面在管内，[热剂量二阶界 (5)](sensitivity.md#长点对的热剂量)给
$$
                \int_{\mathcal T}D_{s',R}\le C R^{3/2}\sqrt L .
$$
于是将 $S_{b,s'}(R)$ 关于 $s'$ 的导数分成管内外，积分一阶微分不等式，并用 $S_{b,t}(R)\le C e^{-m_b(t)R}$，得到
$$
       S_{b,s}(R)\le C
         \exp\left(-m_b(t)R+C\delta R^2
                       \sqrt{D+\frac{\log(2+R)}R}\right).
$$
谱测度在 (4) 左端区间的质量至多为右式乘 $\exp\{(m_b(t)-D/2)R\}$。取 $R=\alpha\sqrt D/\delta$，$\alpha>0$ 固定充分小。当 $D^{3/2}/\delta$ 大于足够大常数乘 $\log(2+\delta^{-1})$ 时，$R\ge R_0$ 且 $DR\ge\log(2+R)$，导数误差至多 $DR/4$，证得 (4) 的加强版。反之用 $S_{b,s}(1)$ 控制有界能带总质量即可。

特别若 $m_b(t)>m_b(t\!+\!0)$，在 $s\downarrow t$ 时，任何 $m_b(t\!+\!0)$ 和 $m_b(t)$ 之间的固定能量以下，谱权至多 $C e^{-c/(s-t)}$。确实只需将上面证明的 $D/2$ 换成固定正的能量余量 $m_b(t)-E$，并缩小 $\alpha$。若在某个紧段有共同常数 $c_0,p>0$ 使
$$
       \nu_{b,s}([m_b(s),m_b(s)+\eta])
                    \ge c_0\eta^p\qquad(0<\eta<1),
$$
则在该段中
$$
                  D\le C(\delta\log(2+\delta^{-1}))^{2/3}.
$$
直接用 $\eta=\min(1/2,D/2)$，按 $D\le\delta$ 与 $D>\delta$ 分开即可。若下界换为 $c_0 e^{-C_0/\eta^p}$，同理得 $D\le C \delta^{1/(p+3/2)}$。两种边缘下界都是额外条件。带荷质量壳在联合谱支撑内尚不给出这些定量权重。

## 热量移向横向无穷远

若 $D>0$，则对每个随 $R,u$ 可测变化的区域 $\mathcal U_{u,R}$，只要
$$
         \sup_{u\in[t,s]}|\mathcal U_{u,R}|
                   \le c_* R (D/\delta)^2 ,
$$
有
$$
        \liminf_{R\to\infty}\frac1R
              \int_t^s du \int_{\mathcal U_{u,R}^c}D_{u,R}(x)\,d^3x
                                    \ \ge D/2 .                     \tag{5}
$$
确实区域内热量按上述二阶界除 $R$ 后积分至多 $C\sqrt{c_*}D$。同理，由[大盒尾 (4)](sensitivity.md#长点对的热剂量)可在 (5) 中只取 $|x_\perp|_\infty\ge c D/\delta$ 的区域。若 $t$ 是跳点则 $\delta\downarrow0$ 时有正比例的响应在任意给定的管外。

更一般地，对紧段内部的紧区间 $J$，记
$$
    \Psi_J(w)=\limsup_{R\to\infty}\frac1R
       \int_Jdu\int_{|x_\perp|_\infty>w} D_{u,R}(x)\,d^3x .
$$
则对任意可测 $E\subset J^\circ$，
$$
            \mu_b(E)\le C w|E|+\Psi_J(w)\qquad(w\ge1).             \tag{6}
$$
对相对开集，内管按时间都限制在 $O(R)$ 后体积至多 $C R w^2$，二阶界给每单位时间的代价至多 $Cw$，余下在长盒外的误差一致指数小。按正测度弱极限的开集不等式得 (6)，再用 Lebesgue 外正则性即可。于是 $\Psi_J(w)\to0$ 足以使 $\mu_b$ 在 $J^\circ$ 绝对连续，若还满足 $O(w^{-\alpha})$，$\alpha>0$，则 $\mu_b(E)\le C_J |E|^{\alpha/(1+\alpha)}$，斜率属于弱 $L^{1+\alpha}$。这是充分条件，不能由 (4) 的未归一横向界推出固定宽度的紧性。
