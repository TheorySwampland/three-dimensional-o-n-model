# 首穿点的中性配对

**研究推导，待复核。** 延续[真实首穿的两列计数](raise.md)。把角计数的两种移位合并后，割上只剩**在两点之间搬运一个单位净荷**的项。同一条首穿边上这项恒为零。合并所弃的误差和可见微分项，在至多 $R^{1-\epsilon}$ 个随计数及首穿位置而变的点上，合计的绝对费用趋于零。

## 以首穿处作公共参照

保留原文的 $f,g,h,t>0$ 的设置，特别是 $0\le g\le h$，$t$ 固定。下述估计不需 W，把旋转配对认作原桥时才用 W。取总荷为一的表 $n$，略去高斯记录 $y$，记 $B=B_b,\ m=m_b$。写
$$
 \begin{aligned}
  q_j^-&=n-\mathbf1_{j-},\qquad q_j^+=n+\mathbf1_{j+},\qquad
  q_j^*=\begin{cases}q_j^-& n_{j-}>0,\\ q_j^+& n_{j-}=0,\end{cases}\\
  A_j^-&=\sqrt2 e^{-u}\sqrt{n_{j-}}\,\partial_j B(q_j^-),\qquad
  A_j^+=-\sqrt2 e^u\sqrt{n_{j+}+1}\,\delta_j B(q_j^+),\qquad
  J_j=A_j^-+A_j^+ .
 \end{aligned}
$$
负指数的整项作零。由 $D_bB_b=0$ 知 $\sum_j J_j=0$。在 $Y_{a,p}$ 非零处 $n_{p-}\ge1$。于是以
$$
 \begin{aligned}
   L_{pj}&=J_j\big[m(q_j^*)-m(q_p^-)\big],\\
   E_j&=\mathbf1_{\{n_{j-}>0\}} A_j^+
               \big[m(q_j^+)-m(q_j^-)\big]
 \end{aligned}
$$
记两项，有
$$
     \sum_j D_j=\sum_j(L_{pj}+E_j),\qquad L_{pp}=0.                 \tag{1}
$$
这里 $D_j$ 是[原旋转式](raise.md#把辅助预测放进旋转)中的离散项。公共参照是在求全体 $j$ 之和时更换的。分配给单条边的量按 (1) 重新定义，未主张原 $D_p$ 本身趋零。

对[原文 (5)](raise.md#临界结论)中任意权 $w_{pj}(n,u)$，候选列数至多 $R^A$，每行和至多 $L$，有
$$
 \boxed{\quad
    \int_0^1\!\!\int\sum_{p,j} w_{pj}
       |Y_{a,p}^\chi|\big(|G_j|+|E_j|\big)\,d\lambda\,du
          \ \lesssim_{t,A}\ \log^3(2+R)\sqrt{L/R}.
       \quad}                                                      \tag{2}
$$
积分依旧取周期柱的热力学上极限。因此 W 下，在[真实首穿式 (4)](raise.md#临界结论)中先按 (1) 改写，再对 $u$ 平均。可在权 $w$ 所占的部分只保留 $L_{pj}$，其余位置仍保留 $G_j+E_j+L_{pj}$，误差满足 (2)。特别在任意预定多项式盒内，$j=p$ 的全部贡献可抹去。至于 $j\ne p$，有 $|L_{pj}|\le |J_j|/t$，由[原文 (2)](raise.md#把辅助预测放进旋转)经过中间表 $n$ 即得。

## 二阶可见微分

令 $I$ 为上述预定候选列，$\partial_{j\alpha}$ 表 $y_j$ 的任一可见坐标微分。对 $K=\log(2+R)$ 有
$$
  \int_0^1\int H_a H_b\sum_{j\in I}\sum_\alpha
      |\partial_{j\alpha}^2m_b|^2\,d\lambda\,du
            \ \lesssim_{t,A}\ K^5/R .                              \tag{3}
$$
说明从[原文 (6)](raise.md#辅助场下的连续能量)的一阶能量得到 (3) 的步骤。该能量已经包括所有可见坐标，因为 Mehler 演化作用在整个可见向量上。

固定计数及其他实坐标，仅留 $v=y_j^\alpha$。在 $H_a H_b\,d\lambda$ 下，$v$ 的条件律是均值一致有界、方差一的正高斯混合。事实上展开角权，固定可见自旋以后每个角系数皆非负，$v$ 只出现在可见实场中。$m_b(v)$ 是两个 Laplace 积分之比，分母的指数斜率一致有界，分子的插入至多为 $\|g\|_1\lesssim R$。在离实轴固定小距离的条带内，分母旋转的实部至少为实轴取值的一半，故 $m_b$ 在该条带解析且模至多 $CR$。各固定阶微分在较窄条带内亦有此界。

给定 $D>A+4$。去掉 $|v|>C_D\sqrt K$ 的部分，对二阶微分平方的条件积分误差至多 $R^{-D}$。余下分成长度 $\ell\asymp K^{-1/2}$ 的小区间，常数取小使每个区间在上述窄带的一圆盘的同心半径一半之内。区间内条件密度最大最小比一致有界。将 $\partial_{j\alpha}m_b$ 在中点截取到 $d=\lceil C'_D K\rceil$ 次的 Taylor 多项式，由 Cauchy 估计可使函数及一阶导数的误差均至多 $R^{-D}$。长度 $\ell$ 的区间上
$$
               \|P'\|_2^2\lesssim d^4\ell^{-2}\|P\|_2^2 .
$$
例如在 $[-1,1]$ 上按标准正交 Legendre 多项式展开，用分部积分知导数矩阵第 $i,j$ 元在 $i<j$ 时模至多 $\sqrt{(2i+1)(2j+1)}$，其余为零，取矩阵平方和界。比较区间内权重后再合计，得到二阶微分平方条件均值至多一阶的 $O_D(K^5)$ 倍加 $O_D(R^{-D})$。对所有坐标求和即得 (3)。

## 一对反号腿

当 $n_{j-}>0$，令 $\nu$ 是右侧以 $H_b(q_j^-)$ 归一、保留外场 $t$ 的可见自旋条件律。两表只相差一对反号腿，故
$$
 \begin{aligned}
 \frac{H_b(q_j^+)}{H_b(q_j^-)}
    &=\frac{c_j^2}{2\sqrt{(n_{j+}+1)n_{j-}}}\,\nu(|z_{x_j}|^2),\\
 \nu(|z_{x_j}|^2)\big[m(q_j^+)-m(q_j^-)\big]
    &=-\operatorname{Cov}_{\nu}(X_g,|V_{x_j}|^2).
 \end{aligned}
$$
因 $|\delta_j B|\le(|y_j^X|+b_j)B$ 和 $B\le H_b$，得到
$$
   |E_j|\lesssim (1+|y_j^X|)H_b(q_j^-)
       \sum_\alpha\big(|\partial_{j\alpha}^2m_b(q_j^-)|
                          +|\partial_{j\alpha}m_b(q_j^-)|\big).     \tag{4}
$$
确实每个 $\operatorname{Cov}_{\nu}(X_g,V_{x_j,\alpha}^2)$ 等于
$b_j^{-2}\partial_{j\alpha}^2m_b+2b_j^{-1}\nu(V_{x_j,\alpha})\partial_{j\alpha}m_b$。最近邻割边的 $b_j$ 一致远离零。这里无需控制小半径的逆矩。

按[原文末节](raise.md#可按每份角计数重选位置)置 $W_{l,j}=\sum_p w_{pj}Y_{l,p}$。对 (4) 用 Cauchy，一份取 $H_a H_b$ 乘微分平方，在固定 $j$ 时由 $n\mapsto q_j^-$ 单射及 (3) 支付。另一份为
$$
 \int_0^1\int \sum_{j\in I:\, n_{j-}>0}
      (1+|y_j^X|^2) W_{a,j}(n)^2
                  \frac{H_b(q_j^-)}{H_a(q_j^-)}\,d\lambda\,du .
$$
由 $W_{a,j}=Q_u W_{c,j}$，把 $W_{a,j}^2/H_a$ 界为 $Q_u(W_{c,j}^2/H_c)$。设中心记录为 $y'$，则
$$
  Q_u\big((1+|y_j^X|^2)H_b(q_j^-)\big)(y')
          \lesssim (1+|y_j^{\prime X}|^2) H_c(y',q_j^-).
$$
这是因为在 $Q_u(y',dy)$ 内乘以给定自旋的指数后，$y_j^X$ 的均值是 $e^{-u}y_j^{\prime X}$ 加有界平移，方差不超过一。于是上述另一份至多
$$
       C L\int (1+\max_{j\in I}|y_j^X|^2)\,B_c(z_f)^2\,d\lambda
             \lesssim_A LK .
$$
这里用了 $\sum_j W_{c,j}^2\le L B_c(z_f)^2$，且各 $y_j^X$ 在正权 $B_c(z_f)^2$ 下仍是有界平移的高斯混合。故 $E_j$ 得 (2)，$G_j$ 用原文 (5) 即可。
