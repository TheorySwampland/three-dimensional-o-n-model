# 两对向内读取的双臂前缀渐近独立

**条件定理，研究推导待复核。** 三维零场最近邻自由 XY，取 $\beta_\chi$，假设[磁场有非零全格距极限](../normalization.md)。置 $|x-y|=R$。在 $2x-2y$ 的单份实际配对中，分别从 $x,y$ 两端读取两条臂至各自首次到达 $x+\partial Q_h,y+\partial Q_h$，$1\le h<R/4$，保留当次到达以前的全部时间。右端反读。每端各自的两枚标签有编号，不读两边编号间的配偶指派。将各端平移到零点，联合律记为 $J_{xy}^h$。有
$$
      \boxed{\qquad
      \|J_{xy}^h-\Pi_\infty^h\otimes\Pi_\infty^h\|_{\rm TV}
                       \lesssim(1+\log(R/h))^{-1/2}.
      \qquad}                                                       \tag{1}
$$
这里 $\Pi_\infty$ 是[共同两臂极限](arm.md)。每份内部的两臂在同一张图上，不拆为独立普通臂。结论类似[单桥两端的独立性](../axis/both.md)，只用两端共同读取时配分比的一个方向。

## 单独恢复前缀

记左、右两对出口分别为 $Z,W$，剩余振幅 $p,q$，对应只读一对时的传递权 $d\alpha,d\beta$。下文保留各自的绝对位置，比较概率律时平移回原点。以 $M=K(x-y)\asymp b_R^2$ 记原质量。

沿用[同时切开 (2)](../axis/both.md#两次切开)，
$$
       M\,dJ_{xy}^h=\rho\, C^{pq}(Z-W)\,d\alpha\,d\beta,
       \quad \rho=\frac{\mathcal Z(pq)\mathcal Z(1)}
                        {\mathcal Z(p)\mathcal Z(q)}\ge1 .
$$
确实，两条路在两端的读取段不重叠。中间两正两负有两种指派，恰对应原来的两种指派；若限制指定配偶，便不再是完整的 $C^{pq}$。两次记录支持不交，余振幅如上相乘。

在 $x$ 附近距 $x$ 为 $s$ 量级的[真终点窗](barycenter.md)内取 $z\sim\pi_s$，$h\ll s\ll R$。记
$$
   A_z=C^p(Z-2z),\qquad B_z=C^q(W-2z),\qquad
   A_z'=C^{pq}(Z-2z),\quad B_z'=C^{pq}(W-2z).
$$
两个带撇量均不超过相应的不带撇量。对每张固定的 $q$ 或 $p$ 分别有
$$
 \begin{aligned}
    \int(A_z-A_z')\,d\alpha
     &\le 2\int T_z\mathbf1_{\{\gamma\cap(y+Q_h)\ne\varnothing\}}\,d\mu_{xx},\\
    \int(B_z-B_z')\,d\beta
     &\le 2\int T_z\mathbf1_{\{\gamma\cap(x+Q_h)\ne\varnothing\}}\,d\mu_{yy}.
 \end{aligned}
$$

这是在第一份中保留避开另一处削弱的两臂，继而积回本侧记录，再把 $z$ 的两腿接成一枚实际时间；右侧相反。上界与所固定的另一份记录无关。用[根闭迹命中 (2)](root.md#根闭迹命中小盒)和同处时间二次矩，平均 $z$ 后由 Cauchy 两式上界依次为
$$
      C b_s^2\sqrt{b_R/b_s}\,(h/R)^{1/4},
         \qquad C b_R b_s(h/R)^{1/4}.
$$
又 $\int A_z\,d\alpha=K(x-z)\asymp b_s^2$，$\int B_z\,d\beta=K(y-z)=M(1+O(s/R))$。故在 $\pi_s$ 的平均下
$$
   \iint(A_z B_z-A'_z B'_z)\,d\alpha d\beta
               \lesssim M b_s^2 (b_s/b_R)(h/R)^{1/4}.              \tag{2}
$$
这里先将差放大为 $(A_z-A_z')B_z+A_z(B_z-B_z')$，再各自按上述次序积分。

## 只取中段真空比的一侧

对每份固定的两端记录用 $pq$ 图的[定向内积](../pole/gram.md#有限图内积)。在 $d\alpha d\beta$ 下作直和，**不乘 $\rho$**。取
$$
      e=N_{Z-W},\qquad V_s=L_s^{-1}
                     \operatorname{av}_{z\sim\pi_s} N_{Z+W-4z},
         \qquad L_s=\operatorname{av}_z K(x-z).
$$

有 $(\mathbf1_E e,e)\le M J_{xy}^h(E)$ 对任意联合事件 $E$ 成立。并且
$$
      (\mathbf1_E e,V_s)=L_s^{-1}\operatorname{av}_{z}
                      \iint_E A_z' B_z'\,d\alpha d\beta.
$$
由 (2) 可将两因子同时去撇。此时对每个 $z$ 正是两份独立的真终点前缀律，总质量为 $L_s^{-1}K(x-z)K(y-z)$。而
$$
 (V_s,V_t)\le (L_s L_t)^{-1}\operatorname{av}_{z,w}
          K(z-w) C(2x+2y-2z-2w) .
$$
事实上第一因子由增边得到。对于 $C^{pq}(Z+W-2z-2w)$，补乘 $\rho\ge1$，从两端同号地恢复四根实际路径。因为全部负端在两处读取盒以外，每个前缀都要完成。这就得到上界。

置 $a=\log(R/h)$，取 $0.95 a\le\log(s/h)\le0.96 a$ 的全部二幂等权，$V$ 为相应的 $V_s$ 的平均，只需考虑 $a$ 充分大。按[固定真终点的中介计算](root.md#保留外端的额外二荷因子)，$b_s/b_R\lesssim(R/s)^2$，故
$$
        (e,V)\ge M(1-C/a),\qquad
        \|V\|^2\le M(1+C/a),\qquad
        \|e-V\|^2\lesssim M/a .
$$

因此 $(\mathbf1_E e,e)/M$ 与 $(\mathbf1_E e,V)/M$ 相差至多 $C/\sqrt a$。后者由 (2) 与[单端归一律 (1)](arm.md#任意两枚远磁腿的共同两臂极限)，和 $(\Pi_\infty^h\otimes\Pi_\infty^h)(E)$ 也相差至多 $C/\sqrt a$。这对每个 $E$ 都给出 $J_{xy}^h(E)$ 的下界，取补集给出 (1)。
