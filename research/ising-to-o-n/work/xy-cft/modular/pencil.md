# 正半径的闭二次算子笔

**研究推导，待复核。** 沿用[三种半径和有方向的嵌入](../atlas/causal.md)的 W 假设和符号。只用外楔交的 $\widehat R$，另用[精确能量二次项](../action/speed.md)。在去掉 $p,k$ 的重数空间 $\mathcal K$，记物理质量为 $\mathsf M$。把 $\widehat R>0$ 的部分写成
$$
       \mathcal K_+=L^2(\mathbb R,dx;\mathcal V),\qquad
       \widehat R=e^x,\qquad S_t h(x)=h(x-t).
$$
并未假设零半径子空间对 $\mathsf M$ 约化。以下即使这个子空间与磁场一次空间有非零重叠也适用。

## 结论

在 $\mathcal K_+$ 中，先取 $x$ 支撑紧且 $\widehat R h\in\operatorname{Dom}\mathsf M$ 的向量，记
$$
                    \mathfrak a[h]=\|\mathsf M\widehat R h\|^2.
$$
这个形式稠定可闭。仍以 $\mathfrak a$ 表其闭包。对 $x$ 支撑紧的向量，属于闭形式域的条件仍是 $\widehat R h\in\operatorname{Dom}\mathsf M$。存在 $\mathcal V$ 上的稠定闭非负形式 $C$ 和同形式域上的对称形式 $B$，使
$$
 \boxed{\begin{aligned}
       |B[w]|&\le 2\|w\|\sqrt{C[w]},\\
       A_\tau[w]&=\tau^2\|w\|^2+\tau B[w]+C[w]\ge0,\\
       \mathfrak a[h]&=\int_{\mathbb R}A_\tau[\widehat h(\tau)]\,d\tau .
 \end{aligned}}                                                     \tag{1}
$$
这里 $\widehat h$ 是关于 $x$ 的 Fourier 变换，$P=-i\partial_x$ 对应 $\tau$。右端有限给出完整的闭形式域，域外的纤维值算为正无穷。没有要求 $B$ 由 $\mathcal V$ 上处处定义的算子给出，也没有从 (1) 推出 $P h$ 或 $C^{1/2}h$ 各自平方可积。

## 局部相位的精确系数

对 $\widehat R$，[外楔交的热核比较](oscillator.md#根号的有限传播)和[去掉横向坐标](../action/radial.md#去掉横向坐标)给 $\cos(t\mathsf M)$ 相对于 $\widehat R$ 的传播速度至多一。因此[径向相位](../action/radial.md#乘以径向相位)对 $D=f(\widehat R)$ 给
$$
      \|\mathsf M e^{itD}\zeta\|^2
         =\|\mathsf M\zeta\|^2+t\,b_D[\zeta]+t^2\langle\zeta,\Gamma_D\zeta\rangle,
         \qquad 0\le\Gamma_D\le\operatorname{Lip}(f)^2 .
                                                                    \tag{2}
$$
$D$ 有界且 $f$ Lipschitz 时，$D$ 在 $\mathsf M$ 图范数有界，证明同[有界截断](oscillator.md#根号的有限传播)的 Fourier 积分。$\Gamma_D$ 与 $\widehat R$ 对易。

固定 $0<a<b$，将 $r$ 截在 $[a,b]$ 得 $D$。对 $\zeta\in\operatorname{Dom}\mathsf M$ 支在 $a<\widehat R<b$，有
$$
                     \langle\zeta,\Gamma_{D^2}\zeta\rangle
                               =4\|\widehat R\zeta\|^2.              \tag{3}
$$
事实上，在 $p,k$ 两因子取光滑紧支 $h(p)g(k)$，$p$ 远离零。用
$$
      P_u=(k^2+\mathsf M^2)/(4p),\qquad
      \widehat Q=p(Y^2+\widehat R^2),\quad Y=-i\partial_k .
$$
把 $h g\zeta$ 代入[抛物线精确式 (5)](../action/speed.md#抛物线)。在每个 $p$ 上，$e^{-ispY^2}$ 对 $k^2/(4p)$ 的能量二次项正好是 $p\|Yg\|^2\|\zeta\|^2$，由 Fourier 变换直接算出。剩余项由 (2) 给 $p\|g\|^2\langle\zeta,\Gamma_{D^2}\zeta\rangle/4$。比较 $s^2$ 系数并约去共同正因子即得 (3)。

对多项式 $q$ 有 $\Gamma_{q(D)}=q'(D)^2\Gamma_D$。为说明这一点，在 $\mathsf M$ 图域上的双线性配对中，记 $L_D,R_D$ 为第一、第二槽先乘 $D$，取实系数多项式。对能量形式 $m(\eta,\zeta)=\langle\mathsf M\eta,\mathsf M\zeta\rangle$，(2) 给
$$
     \Gamma_D=-\tfrac12(L_D-R_D)^2 m .
$$
在 $q(L_D)-q(R_D)$ 中提出 $L_D-R_D$，余下的除差算在 $\Gamma_D$ 上时两槽相等，故给 $q'(D)$。数值式 (3) 于是给开谱段上 $\Gamma_D=1$。这里图域中支于开谱段的向量在该段稠密，取光滑谱截断即可。以多项式在 $[a,b]$ 连同一阶导数一致逼近对数，(2) 对两函数之差的估计和极化给 $\Gamma_{\log D}=D^{-2}$ 在此段成立。特别，对最初定义域中每一向量，
$$
             \mathfrak a[e^{itx}h]=\mathfrak a[h]+t\,\mathfrak b[h]
                                                        +t^2\|h\|^2,\qquad
             |\mathfrak b[h]|\le 2\|h\|\sqrt{\mathfrak a[h]} .       \tag{4}
$$

## 闭包和紧支撑

初域稠密由上一节的开段截断及 $\widehat R^{-1}$ 在这些段上有界得到。设初域中 $h_n\to0$ 且 $\mathsf M\widehat R h_n\to z$。先取 $x$ 支撑紧的 $\zeta\in\operatorname{Dom}\mathsf M^2$。由余弦的有限传播和
$$
            2t^{-2}(1-\cos(t\mathsf M))\zeta\longrightarrow\mathsf M^2\zeta ,
$$
$\mathsf M^2\zeta$ 在 $\widehat R$ 上仍支在原来的紧区间内。故
$$
          \langle z,\mathsf M\zeta\rangle
             =\lim_n\langle h_n,\widehat R\mathsf M^2\zeta\rangle=0 .
$$
任意 $x$ 支撑紧的 $\zeta\in\operatorname{Dom}\mathsf M$ 可用上述向量在图范数逼近。取 $F(\epsilon\mathsf M)\zeta$，其中 $F$ 是 Fourier 变换光滑紧支的偶 Schwartz 函数且 $F(0)=1$。传播速度保证对充分小的 $\epsilon$，支撑离零仍有正隙。因此 $z$ 对初域的整个像正交，$z=0$，得到可闭性。

(4) 由图范数连续性延至闭包。于是对每个 $\chi\in C_c^\infty(\mathbb R)$，乘 $\chi(x)$ 在闭形式图范数有界，由 (4) 作 Fourier 积分即可。若闭形式域中 $h$ 支撑紧，以 $\chi=1$ 覆盖其支撑，把任意一列初域逼近乘 $\chi$，可设逼近有共同紧支撑。$\widehat R$ 在该段有界，由 $\mathsf M$ 的闭性恢复初域条件。

## 频率纤维

因 $S_t^*\widehat R S_t=e^t\widehat R$ 和 $S_t^*\mathsf M S_t=e^{-t}\mathsf M$，闭形式 $\mathfrak a$ 平移不变。其非负自伴算子在频率变量上可分解，记纤维闭形式暂为 $q_\tau$。对每个固定实 $t$，由 (4) 有
$$
      \sqrt{q_{\tau+t}[w]}\le \sqrt{q_\tau[w]}+|t|\|w\|
                                                         \tag{5}
$$
对几乎每个 $\tau$ 及该处形式域中所有 $w$ 成立，反向亦同。具体地，先对任意 $\delta>0$ 用
$$
      \mathfrak a[e^{itx}h]
        \le(1+\delta)\mathfrak a[h]+(1+\delta^{-1})t^2\|h\|^2.
$$
取 $q_\tau$ 的关联算子 $A(\tau)$，在频率端用 $(1+A(\tau))^{-1/2}w_j$ 乘任意有界可测集的示性函数测试，$w_j$ 遍历稠密可数有理线性空间。局部化不等式后由闭性延至纤维图域，再对有理 $\delta>0$ 优化即得 (5)。这里磁空间可分，稠密集可数。上述条件以可数测试和形式的单调谱截断表达，故在 $(\tau,t)$ 上可测。

Fubini 给一处基准 $\tau_0$，使几乎每个 $\tau$ 的形式域都等于 $q_{\tau_0}$ 的域 $\mathcal D$，且 (5) 两向估计相对于该基准均成立。特别在局部有界频段，图范数在去掉一个零集后等价常数一致。对任意 $w\in\mathcal D$，用频率紧支标量测试乘 $w$，(4) 的中心二阶差为 $2t^2\|h\|^2$，故
$$
             q_{\tau+t}[w]+q_{\tau-t}[w]-2q_\tau[w]
                         =2t^2\|w\|^2
$$
为分布等式。除以 $t^2$ 并取极限，给 $q_\tau[w]-\tau^2\|w\|^2$ 对 $\tau$ 仿射。其两个系数由有界段上的两个矩给出，在 $\mathcal D$ 图范数连续。取图稠密可数集后一同延拓，得到几乎处处对整个 $\mathcal D$ 成立的 (1)。新多项式按连续性在每个 $\tau$ 非负，且 (5) 相对于基准的两向估计也延至所有 $\tau$。特别 $C$ 在这个域上闭。最后由非负二次式得 $B$ 的界。

(1) 给的是正半径内部的微分表达。它没有规定零半径边界条件，亦未证明 $B$ 消失。这一项保留了外楔交的速度一次项与精确伸缩之差。
