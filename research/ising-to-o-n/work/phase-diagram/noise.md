# Q1　长链响应的主涨落为何不给温度方向

沿用[路径揭示](reveal.md)。取 $\beta_n\to\beta$ 有序，$h\downarrow0$，$V=n^3$，$hV\to\infty$。令 $\mathcal G$ 记录完整无色图（含所有开链和闭环），也可加入有限环的选择，暂不记录开链的时钟。写
$$
 O=\#\{\text{开链}\},\quad
 M=\langle s_0^e\rangle,\quad \mu=\mathbb E O=hVM/2,\quad
 \chi=\operatorname{Var}\Big(\sum_i s_i^e\Big).
$$
本页 $\chi$ 是整盒方差，没有除以体积。用 $K$ 计全图格边副本数。$e$ 是磁化方向。对 $0<p\le1$ 记 $\xi_P(p)$ 为开链仍隐藏的指标，各概率用同一组独立时钟。$g_i(p)$ 是场 $h\sqrt p$ 的条件标量均值，$\Delta_P g_i$ 表示将一条开链从可见改为隐藏的增量。定义
$$
 \begin{aligned}
     B_p&=\frac{h}{2\sqrt p}\sum_i g_i(p),&
     a_P(p)&=\frac{h\sqrt p}2\sum_i\Delta_P g_i,\\
     W_P&=\alpha h\ell_P/2,&
     Z_p&=\sum_{P\ {\rm open}}(\xi_P(p)/p-1) W_P,\qquad
                     \alpha=\frac{m_*(\beta)}{2d(\beta)} .
 \end{aligned}
$$
$B_p$ 在此专指归一化条件链数，与[路径揭示](reveal.md)中的条件能量记号不同。

## 一　主项与余项

固定 $0<p<q<1$。以下结论不给 $h$ 和体积之间添加其它限制，
$$
 \boxed{\begin{aligned}
   \mathbb E|(B_p-B_q)-(Z_p-Z_q)|^2 &=o(\mu),\\
   \int_p^q\frac1{r^2}\mathbb E\sum_P
                          (a_P(r)-W_P)^2\,dr&=o(\mu),\\
   \mathbb E(Z_p-Z_q)^2&\sim \tfrac\mu2(1/p-1/q).
 \end{aligned}}                                                      \tag{1}
$$
此外，给定 $\mathcal G$ 后 $(Z_p-Z_q)/\sqrt\mu$ 的条件分布依概率趋于中心正态，方差 $(1/p-1/q)/2$。对任何固定有限组增量亦成立，不交的时间区间给独立极限。由第一式可将 $Z$ 换成 $B$。由定义，对每个有限体积就有
$$
             \mathbb E[Z_p-Z_q\mid\mathcal G]=0 .                    \tag{2}
$$
所以这项与真实变温的得分 $K-\mathbb E K$ 严格正交，虽然后者与链长当然可以相关。

## 二　两个方差的相消

令 $O_r=\sum_P\xi_P(r)$，$\chi_r=\mathbb E\operatorname{Var}(\sum_i x_i\mid H_r)$。由场腿数 $2O$ 的生成函数，
$$
          \operatorname{Var}O=\mu/2+h^2\chi/4.
$$
给定全图，$O_r$ 为独立抽稀。给定 $H_r$，$O_r$ 是标量图的开链数，因此其条件均值为 $rB_r$，平均条件方差为 $r\mu/2+h^2r\chi_r/4$。将两种全方差分解相等，得到
$$
  \mathbb E B_r=\mu,\qquad
  \operatorname{Var} B_r
     =\frac{1-r}{2r}\mu +\frac{h^2}{4}\left(\chi-\frac{\chi_r}r\right).
                                                                        \tag{3}
$$
$B_r$ 随 $r$ 下降为鞅。故 $\mathbb E(B_p-B_q)^2$ 是两个方差之差，真实纵向的 $\chi$ 完全消掉。对固定 $0<r<1$，[逐条响应式 (9)](influence.md) 给 $h\chi_r/V\to0$，故
$$
        \mathbb E(B_p-B_q)^2/\mu\to(1/p-1/q)/2 .
$$
由[开链长度律](recolor.md)，$\sum_P W_P^2/\mu\to1/2$ 于 $L^1$，而 $\mathbb E\sum_P W_P^4=O(\mu)$。所以第二个过程的增量有相同的方差极限，且给定全图的独立链求和满足 Lindeberg 条件（依概率）。单个币的过程 $\xi_P(r)/r$ 是反向于 $r$ 的鞅，不交增量正交。对线性组合应用条件中心极限定理，得所述有限维条件正态极限。

给定全图及所有币在 $q$ 的状态，$Z_p-Z_q$ 均值为零，故与 $B_q$ 正交。又逐币差分给出
$$
        \mathbb E[B_p(Z_p-Z_q)]
                    =(1/p-1/q)\mathbb E\sum_P W_P a_P(p).
$$
确实 $B_p$ 对该币的差为 $a_P(p)/p$，与 $\xi_P(p)$ 的条件协方差只需乘 $p(1-p)$，与 $\xi_P(q)$ 的则乘 $p(1-q)$。由[长链增量式 (2)](allocation.md)取 $F(x)=x$，平移平均后
$$
                 \mu^{-1}\mathbb E\sum_P W_P a_P(p)\to1/2 .
$$
由此极化即得 (1) 第一式。

在 $r$ 的时钟出现时，$B_r$ 跳量为 $-a_P(r)/r$。像[能量鞅的平方变差](reveal.md)式 (6) 那样，按时钟积分得到
$$
       \mathbb E(B_p-B_q)^2
                =\int_p^q r^{-2}\mathbb E\sum_P a_P(r)^2\,dr .
$$
这一步只对单个鞅计算，无须假定 $B,Z$ 在同一个信息族下都是鞅。上一段的混合矩收敛可对 $r$ 积分，因为[无迹耦合式 (4)](allocation.md)给
$\mathbb E\sum_P W_P a_P(r)\le\alpha h V d_n/2$。代入平方展开即得 (1) 第二式。

## 三　不取增量时的精确差额

对 $0<p<1$ 置 $\widehat B_p=\mathbb E[B_p\mid\mathcal G]$。由上面的逐币差分，有限图上有
$$
 \begin{split}
 \operatorname{Var}\widehat B_p
 &\le\operatorname{Var}(B_p-Z_p)\\
 &=\frac{h^2}{4}\left(\chi-\frac{\chi_p}p\right)
   +(1/p-1)
       \left(\frac{\mu}{2}+\mathbb E\sum_P W_P^2
                           -2\mathbb E\sum_P W_P a_P(p)\right)\\
 &=\frac{h^2\chi}4+o(\mu).
 \end{split}                                                         \tag{4}
$$
在有序紧区间上，取 $\alpha$ 为各点的本温度值，上述余项一致，因所有输入都可沿变温收敛列使用。特别，若 $\eta\downarrow0,\ \eta V\to\infty$，对场 $h$ 在 $[\eta,2\eta]$ 上取均匀平均，则
$$
    \sup_{\beta\in J}\frac1\eta\int_\eta^{2\eta}
        \frac{\operatorname{Var}\widehat B_p}{\mu}\,dh \to0
             \qquad (J\text{ 为有序紧区间}).
$$
因为 $\chi/V=\partial_h M$，两端的 $M$ 一致趋于同一个正值函数，且在 $J$ 上有正下界。无须逐场交换撤场与场导数。

## 四　余项相对于磁化的必要尺度

固定 $h$ 变温。用 $s=\log\beta$，$\mathcal G$ 的时钟和颜色选择不含额外的温度权。由[真实变温式 (5)](allocation.md)，
$$
   \partial_s\mu
       =\mathbb E\partial_s^{\rm fix}B_p+
                                  \operatorname{Cov}(\widehat B_p,K),
              \qquad \partial_s^{\rm fix}B_p\ge0 .
$$
因此若 $a<b$，$M_a>M_b$，有
$$
 \boxed{\quad
 \int_a^b \frac{V\operatorname{Var}\widehat B_p}{\mu^2}
                                      \frac{d\beta}{\beta}
 \ \ge\
 \frac{\left(\log(M_a/M_b)+
      \displaystyle\int_a^b\frac{\mathbb E\partial_s^{\rm fix}B_p}{\mu}
                                \frac{d\beta}{\beta}\right)^2}
          {(\mathbb E_b K-\mathbb E_a K)/V} .
 \quad}                                                              \tag{5}
$$
这里只用了两次 Cauchy 和 $\partial_s\mathbb E K=\operatorname{Var}K$。分母至多 $3b$。若有序分支存在有限右端，先取分支内部 $a<b$ 的弱场极限下界，再令 $b$ 趋右端，左侧必须发散。

这里有两个不同尺度。式 (4) 平均后使方差为 $o(hV)$。若想只靠方差排除 (5)，在固定正磁化区间内就需要达到 $O(h^2V)$ 的尺度，并在小磁化处保留 $\mu^2$ 的归一化。即使给出任意固定阶的主项相对精度，也要检查它是否足以弥补这个 $h$ 因子。另一种办法是直接控制余项与 $K$ 的带符号相关。长链改色的主项在 (2) 已经完全消失，不能单靠它的大方差或正性决定该相关的符号。
