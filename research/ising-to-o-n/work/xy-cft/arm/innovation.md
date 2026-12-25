# 扣除线性回归后的全阶磁预测

**研究推导，待复核。** 取[整盒报告](report.md)的匹配参考情形，$D$ 有界，$A=\mathbb E UU^{\mathsf T}$，$U_i=a^{3/2}z_a s_i$。只需所有固定精度下真实报告对匹配高斯的某个 $1+\epsilon$ 阶密度矩和 $\|A\|_{\rm op}\le C_D$。由[匹配镜像 (6)](../pressure/mirror.md)，在
$$
       0\le\mathbb E[\phi_a(x)\cdot\phi_a(y)]
                    \le C (|x-y|+a)^{-31/20}                         \tag{1}
$$
下有这些输入。此处允许 $\operatorname{Tr} A^2$ 无界。

## 主估计

读 $b=LU+Z$，其中 $L^{\mathsf T}L\preceq TI$，$Z$ 是独立标准高斯。以 $P$ 为报告律，$\Gamma$ 为匹配中心高斯律，$Q$ 是任意实际输入律，要求 $dQ/d\Gamma$ 在某个 $L^{1+\eta}(\Gamma)$ 中一致有界，包括 $Q=P$。相应的线性回归为
$$
    \Sigma=I+LAL^{\mathsf T},\qquad
    m_0=AL^{\mathsf T}\Sigma^{-1}b,\qquad
    H=A-AL^{\mathsf T}\Sigma^{-1}LA .
$$
以 $:x^{\otimes n}:_H$ 表生成函数
$\exp(v\cdot x-\frac12v^{\mathsf T}Hv)$ 在 $v=0$ 的 $n$ 阶导数。$H$ 可退化。

对任意固定 $1\le p<\infty$ 和全部 $n\ge1$，
$$
  \boxed{\quad
  \left\|\ \left\|\mathbb E_{\rm mod}
              [:(U-m_0)^{\otimes n}:_H\mid b]\right\|_{\rm HS}
                                  \right\|_{L^p(Q)}
          \le C_p^n\sqrt{n!}.\quad}                                   \tag{2}
$$
特别在 $n=1$ 时，这给整个非线性预测减去线性预测的普通欧氏长度界。在 $n=2$ 时，再扣除 $n=1$ 的张量平方，得到后验协方差减去 $H$ 的 Hilbert–Schmidt 范数的任意固定阶矩界。$p$ 阶结论允许在观察 $b$ 后再选任意单位张量收缩。

**证明。** 用独立噪声追加 $Y'=U+Z'$。以 $f$ 表联合报告 $(b,Y')$ 对匹配联合高斯的密度。联合精度矩阵至多 $(T+1)I$，故某个 $1<r\le2$ 上的 $\|f\|_r$ 一致有界。在匹配高斯下，给定 $b$ 后 $Y'$ 的条件律为 $\Gamma'_b=\mathcal N(m_0,I+H)$。令 $F_b$ 为真实条件律相对 $\Gamma'_b$ 的密度，则
$$
       \mathbb E_P\|F_b\|_r
        =\int\left(\int f(b,y)^r d\Gamma'_b(y)\right)^{1/r}d\Gamma(b)
        \le C .
$$
由[整盒小负矩与错配转移 (1)–(2)](report.md)，某个固定 $\kappa>0$ 上 $\mathbb E_Q\|F_b\|_r^\kappa\le C$。

将追加报告降至 $Y'_u=\sqrt u\,U+Z'$，$0<u<1$。在给定 $b$ 后，参考变为 $\mathcal N(\sqrt u\,m_0,I+uH)$，相应的条件密度写作 $F_{b,u}$。白化后高斯通道的最大相关系数平方至多
$$
        \rho^2=u(1+\|H\|_{\rm op})\le u(1+\|A\|_{\rm op}).
$$
取 $u=u(p)$ 充分小。按[降剂时的正反超收缩](report.md#在纯噪声参考下放大一小格)，对 $P_0=\max(p,2)$ 同时有
$$
     \mathbb E_Q\int F_{b,u}^{\pm P_0}
                         d\mathcal N(\sqrt u\,m_0,I+uH)\le C_p .
$$
这里使用的插值指数为 $P_0 r|w-1|/(w(r-1))$，其中 $w=1+(\pm P_0-1)\rho^2$。取 $u$ 使 $0<w\le r$ 且指数不超过 $\kappa$ 即可。

记 $B_u=(I+uH)^{-1/2}$。在白化坐标 $B_u(Y'_u-\sqrt u\,m_0)$ 中把 Hermite 生成函数先对 $Z'$ 积分，指数中余下
$$
       \sqrt u\,v^{\mathsf T}B_u(U-m_0)
                       -\tfrac{u}{2}v^{\mathsf T}B_u H B_u v .
$$
因此 $F_{b,u}$ 的第 $n$ 阶 Hermite 投影二范数是
$$
   \frac{u^{n/2}}{\sqrt{n!}}\,
        \left\| B_u^{\otimes n}
               \mathbb E_{\rm mod}[:(U-m_0)^{\otimes n}:_H\mid b]
          \right\|_{\rm HS}.
$$
用 $\|B_u^{-1}\|_{\rm op}\le C_D$ 和整个密度的二范数界，便得 (2)。

## 空间分离时去掉线性中心

设 $B$ 为 $D$ 内格胞表，$A_B=A_{BB}$。若
$$
                  \|A_{B,D} L^{\mathsf T}\|_{\rm HS}\le C,            \tag{3}
$$
则 (2) 可加强为
$$
  \left\|\ \left\|\mathbb E_{\rm mod}
              [:U_B^{\otimes n}:_{A_B}\mid b]\right\|_{\rm HS}
                                  \right\|_{L^p(Q)}
          \le C_p^n\sqrt{n!}.                                        \tag{4}
$$
即只须扣除同一报告词内部的先验收缩。事实上 $K=(A-H)_{BB}\succeq0$，$\operatorname{Tr}K\le C^2$。在 $\Gamma$ 下 $m_{0,B}$ 是协方差 $K$ 的中心高斯。故 $\|\ \|m_{0,B}\|\ \|_{L^j(Q)}\le C\sqrt j$，$j\ge1$，用高斯各主轴的矩、Minkowski 和 $Q$ 的密度正矩即可。展开出 $k$ 条单腿与 $l$ 对收缩，$k+2l=n$，得
$$
  \left\|\ \left\|:m_{0,B}^{\otimes n}:_K\right\|_{\rm HS}\right\|_{L^p(Q)}
  \le \sum_{k+2l=n}\frac{n!}{k!2^l l!}(C\sqrt{pk})^k C^{2l}
  \le C_p^n\sqrt{n!}.
$$
零次项按一计。末式例如用 $k^{k/2}\le C^k\sqrt{k!}$、$\sqrt{(2l)!}\le 2^l l!$。将这个生成函数乘 (2) 在 $B$ 上的生成函数，由 $H_{BB}+K=A_B$、Hölder 与 $\sum_{j=0}^n\sqrt{\binom nj}\le C^n$ 得到 (4)。

若 $L$ 忽略 $B$，$B$ 是边长 $b_0\ge a$ 的格胞立方体，则 (1) 保证 (3)，即使观测紧贴其余六面。具体地，记 $\alpha=31/20$，则
$$
       \|A_{B,D\setminus B}\|_{\rm HS}^2
          \lesssim b_0^{6-2\alpha}.
$$
距离为 $r\le b_0$ 的二进档中，内部点限于厚 $O(r)$ 的边界层，该档贡献至多 $C b_0^2 r^{4-2\alpha}$。更远的档贡献至多 $C b_0^3 r^{3-2\alpha}$，两边均可求和。正距分离的任意两块自然也有 (3)。

## 匹配单点

以 $a=1/R$，$U_i=s_i/\sqrt{X_R}$ 取单位，$X_R$ 为半径 $R$ 的盒磁化率。若 $Q=P$，且 $L$ 支撑在距 $i$ 至少 $cR$、至多 $CR$ 的格点上，有
$$
        \boxed{\qquad
          \mathbb E_P|\mathbb E[s_i\mid b]|^2
                         \le C_{c,C,T}X_R/R^3 .
                  \qquad}                                          \tag{5}
$$
将目标点与观测一起平移 $\asymp_c R^3$ 次，使目标点布满以 $i$ 为中心、边长 $cR/4$ 的小盒，所有平移后的观测均避开该盒。给出稍大固定区域中该小盒以外的全部 $T$ 精度报告，足以模拟每次平移后的试验。目标点预测平方均值在加强报告时不减。用 (4) 的一次项求和即得 (5)。

这里没有把 $n\ge2$ 的 (4) 改成原始未扣除的磁张量。即使不给任何报告，$n=2$ 的原始张量在平方泡图发散时也没有这样的全盒界。单点预测若允许观测一直深入目标点，线性预测本身也可能有额外代价。
