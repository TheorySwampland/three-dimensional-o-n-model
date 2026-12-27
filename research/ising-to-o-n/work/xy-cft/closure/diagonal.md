# 在原图单份外角上，两种预定内端要求不能同时出现

**原格推导，待复核。** 用[两份内角](hinge.md#两份内角和两份外角)的起始几何，$D$ 仍为法向沿 $y$ 的矩形。在本页只用[交换前的两个半幅及其配对 (6)–(7)](../density/swap.md#选择同一份外端权)。下面改用**单份真实角**，不交换，带外角亦只需要一份。

## 一份内外角

令 $P$ 为仅在 $z$ 两外壁及 $|x|\le s,\ y=\pm R$ 短墙钉正的真实板，$\nu$ 再在两侧删去 $D,\rho D$。$x=0$ 的内外两截面真角记 $v,u$，$v$ 是 $|y|<R$ 的全部角，$u$ 是 $|y|>R$ 两条外臂的全部角。内角用乘积 Haar，外角底测度取 $P_U$，与[两份内角](hinge.md#两份内角和两份外角)相同。相对该底测度，
$$
                     P_{v,u}=B(v,u)^2,\qquad
              \nu_{v,u}=B_D(v,u)^2/\|B_D\|_{\rm HS}^2 .
$$
这里用给整份真实外角后的半幅，初始配对由固定内截面的局部核给出。$F,G$ 是[两枚预定乘子](../density/swap.md#两枚有界乘子)，其中 $G=g_m/(C_R'a)$，$a$ 是内柱一对自由帽所得的中面平方根。定义
$$
 \begin{aligned}
  p(u)&=E_P[F(v)\mid u],\qquad r(u)=E_P[G(v)\mid u],\\
  M(du)&=E_\nu[F(v)\mid u]^{1/2}r(u)^{1/2}
                          \sqrt{d\nu_U\,dP_U}.
 \end{aligned}
$$
$U$ 表外截面。$M$ 是两份带内测的外边缘的几何平均，不要求为概率。则
$$
 \boxed{\begin{gathered}
      E_{P_U}\sqrt{p\,r}\longrightarrow0,\qquad
           \liminf_n M(1)>0,\\
      \liminf_n E_P F>0,\qquad \liminf_n E_P G>0 .
 \end{gathered}}                                                   \tag{1}
$$
$G$ 的非零区域可以完全用内柱的热半幅之比表示。两种要求各自都有正质量，但给出全部外角后，二者不能再各有正的条件质量。

## 从非对角配对到同一份外角

对 $0\le A\le1$，写
$$
      l_A(u)=\int A(v)a(v)B(v,u)\,dv,\qquad
      m_A(u)=\int A(v)B(v,u)^2\,dv .
$$
加 $D$ 下标表示把 $B$ 换作 $B_D$。沿用[两端配对 (6)](../density/swap.md#选择同一份外端权)，有
$$
        \int l_F l_G\to0,\qquad \liminf_n\int l_{F,D} l_G>0 .
                                                                    \tag{2}
$$
在 $x=\pm m$ 只把内柱截为半层自由端，与外部断开。在中面得到两份独立角表，内角密度是 $a^2$，外角密度记为 $d^2$，它对 $P_U$ 绝对连续，因为在每个格距的改动都只在有限集上。此时$\|d\|_2=1$。按[增边的逐角上盖](../twoleg/pillar.md#分离改动的费用)，在未截板中有
$$
                 B(v,u)\le C_R a(v)d(u).
$$
这里实际比较的是整份中面角，补回的所有作用到它的距离至少 $m-O(1)$ 格，补边处只需固定数目的分片，允许外臂无界。因此
$$
  \int \sqrt{m_F m_G}
          \le C_R\int d \sqrt{l_F l_G}
          \le C_R\left(\int l_F l_G\right)^{1/2}\longrightarrow0 .
$$
左端即 (1) 的第一项。这一步不需要将一般二阶核限制到对角。

另一方面由 $\|a\|_2=1$，
$$
         l_{F,D}\le\sqrt{m_{F,D}},\qquad
                        l_G\le\sqrt{m_G}.
$$
故 (2) 的第二项至多为 $\|B_D\|_{\rm HS}M(1)$，而 $\|B_D\|_{\rm HS}$ 有共同上界。再用 $M(1)^2\le E_\nu F\,E_P G$，得到 $E_\nu F$ 和 $E_P G$ 的正下界。由于 $F$ 本身不读任一外臂，按[过带的原图比较 (1)](../twoleg/pass.md#几何)有 $E_P F$ 的正下界。该处 $D$ 的 $y$ 投影只占两格，故可在任一预选的外横带操作。

## 两臂上每一条带都能使内端检验消失

给 $J$ 为任意固定有界正长开段，闭包紧含于 $\{|y|>R\}$，取满 $z$ 宽。令 $u_{\rm out}$ 表外角去掉此横带后的部分，写
$$
        r_J^*(u_{\rm out})
             =\operatorname*{ess\,inf}_{u_J}r(u_{\rm out},u_J),
      \qquad
        p_J(u_{\rm out})=E_{P_U}[p\mid u_{\rm out}] .
$$
带内本质极小对通常的条件律或对乘积 Haar 都一样。则在 $M$ 下有
$$
 \boxed{\begin{gathered}
         p\to0,\quad r_J^*\to0\quad\text{依质量},\\
     \lim_{\delta\downarrow0}\limsup_n
               M\{\,\min(r,p_J)\le\delta\,\}=0 .
 \end{gathered}}                                                   \tag{3}
$$
横带可任选左、右一臂上的一条，不必两边同时删去。对可数批同时取值时仍按每一条分别给固定阈值。

先由 $M(H)^2\le E_\nu[F(v)\mathbf1_H]E_{P_U}[r\mathbf1_H]$ 得到 $r$ 的下尾及 $p\to0$，后者用 $E_{P_U}[pr]\to0$。又
$$
      E_P[F(v)r_J^*]\le E_{P_U}[p r]\to0 .
$$
因测试不读 $J$，再用[横带比较 (1)](../twoleg/pass.md#几何)，得 $E_\nu[F(v)r_J^*]\to0$，所以 $r_J^*\to0$ 依 $M$ 质量。对 $p_J\le\delta_n$ 及任意 $\delta_n\downarrow0$，用
$$
            E_P[F(v)\mathbf1_{\{p_J\le\delta_n\}}]\le\delta_n
$$
和同一横带比较，给出 (3) 最后一项。

设 $c>0$ 小于 $M(1)$ 的下极限。由 (3)，在一份 $M$ 质量至少 $c/2$ 的样本上，$r\ge a>0$ 而 $p$ 趋零，对任意预选可数族中前若干条 $J$ 都有 $p_J\ge a_J>0$、$r_J^*$ 趋零。这里各 $a_J$ 先取，所检条数随格距趋于无穷足够慢。该事件在 $P_U$ 下质量至少 $c^2/4$。特别同一个普通外截面样本，对近端 $F$ 原本的条件均值趋零，而删去任一有正宽的远处横带再按原图重抽，就有一份随带而定、对格距一致的正概率使 $F$ 的条件值重新有正下界。由 $E_{P_U}\sqrt{pr}\to0$，这时 $r$ 也会相应降到接近零。

最后一项也可加强为**带内条件质量**的下界。置 $e_J=E_{P_U}[\sqrt{pr}\mid u_{\rm out}]$。由 (1) 有 $E_{P_U}e_J\to0$，故 $e_J\to0$ 依 $M$ 质量。在 $p_J\ge a_J$ 及 $e_J\le\eta_n\to0$ 时，带内按原图重抽，有
$$
    \Pr\{p\ge a_J/2,\ r\le\sqrt{\eta_n}\mid u_{\rm out}\}
            \ \ge\ a_J/2-\sqrt{2/a_J}\,\eta_n^{3/4}.
$$
这给出 (3) 所说的同一份固定检验，且重抽成功只需随带变化的正下界。
