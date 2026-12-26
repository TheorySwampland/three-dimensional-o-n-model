# 在非高斯纪录上计数的四腿尺度比

**研究推导，待复核。** 取[定向荷比](ratio.md)的三维临界自由 XY、$A_s,B_s,\Theta_s$，选 $\rho>3-\alpha$，$\alpha$ 及正下密度二进指标集 $\mathcal E$ 取自[同一批非高斯纪录 (1)](slope.md)。不要求二荷盒和次幂增长。固定足够小的 $\gamma>0$，令
$$
          \Lambda_s=2^{\gamma\,\#\{j\in\mathcal E:2^j\le s\}}.
$$
由该文，有
$$
 \begin{gathered}
     \Lambda_s\gtrsim s^\epsilon,\qquad
     1\le \Lambda_t/\Lambda_s\lesssim (t/s)^\gamma,
       \qquad \Theta_t/\Theta_s\gtrsim(\Lambda_t/\Lambda_s)^4
                            \quad(1\le s\le t),\\
     A_k\asymp a_k,\quad B_k\asymp b_k
                            \qquad(k=2^j,\ j\in\mathcal E).
 \end{gathered}                                                     \tag{1}
$$
第三项只须在 $(s,t]$ 取最后一枚纪录，使用 $\Theta$ 单调及 $V_j-V_i\ge\delta(j-i)-C$。可令 $\gamma<1/8$。$\epsilon>0$ 只依赖所给密度和 $\gamma$。

写 $r=r(p,q),u=r(a,b)$，$t=\min_{i=p,q,\ j=a,b} r(i,j)$，仍以 $r(i,j)=1+|i-j|_\infty$。置
$$
 \begin{gathered}
  \Phi(r,t)=
   \begin{cases}
      1/\Theta_t,&r=1,\\
      \min(1,\Lambda_r/\Lambda_t),&r>1,
   \end{cases}\\
  M_F(p,q;a,b)=F_{pa}F_{qb}+F_{pb}F_{qa},\qquad A_{ij}=A_{r(i,j)}.
 \end{gathered}
$$
则有常数一致的估计
$$
    \boxed{\qquad
       C(p+q-a-b)\lesssim \Phi(r,t)\Phi(u,t) M_A(p,q;a,b).
      \qquad}                                                        \tag{2}
$$
同点同号腿保留完整的真荷比，分开的两腿按其间非高斯纪录的枚数付出指数衰减。若右端用方向实际值 $M_G$ 代替 $M_A$，只需再乘下文的 $H_t^C$。尤其 (2) 右端没有任何全局二荷盒和因子。

## 实际两个方向的版本

记 $g(l)=G(0,l e_1)$，$g(0)=1$。定义
$$
 H_t=1+\sum_{j\ge0}2^{-|j-\log_2 t|/4}
           \log\!\frac{g(2^j)}{g(2^{j+1})}.
$$
由 $g$ 递减及多项式下界，
$$
      \sum_{i=0}^n H_{2^i}\lesssim 1+n,\qquad
      H_s\lesssim H_t\max(s/t,t/s)^{1/4}.                           \tag{3}
$$
第二项直接逐项比较。第一项在 $j\le2n$ 处按 $i$ 求和后望远镜，以上用指数尾。故在 $m=o(n)$ 枚不同尺度上，全部 $H$ 的固定次幂之积至多 $[C(1+n)/m]^{C m}=e^{o(n)}$。

对距离 $s\ge t$ 的任一腿 $x-y$，[定向两端 (2)](ratio.md#定向两端)给
$$
    \frac{P(x-y)+\sqrt{K(x-y)}}{G_{xy}}
                      \lesssim H_t^C/\Theta_t .
                                                                    \tag{4}
$$
事实上该文的 $h_{s-1}\lesssim H_s$，故 $T\gtrsim t/H_t^2$，再用其 (1)。小 $t$ 用普通配对即可。相同理由及[相对梯度 (3)](../../large-charge/directionalratio.md#结论)说明该腿的一端移动至多 $c t/H_t^2$ 时 $G$ 仍可比。

若 $p,q$ 不同且 $\Delta=\Lambda_t/\Lambda_r$ 大于 $C_1 H_t^{C_2}$，取首个 $k\ge r$，$k=2^j,\ j\in\mathcal E$。由 (1)
$$
       \Lambda_k\lesssim\Lambda_r,\qquad
       k/t\lesssim\Delta^{-1/\gamma},\qquad
       \Theta_k/\Theta_t\lesssim\Delta^{-4}.
$$
取 $C_1,C_2$ 充分大，则对 $p,q$ 至 $a$ 的两腿，(4) 的上界小于[裂腿单段 (4)](../pole/split.md#二荷纪录处的一段)所需的小常数乘 $b_k/a_k$，且 $8k$ 内的二点可比。于是
$$
       C(p+q-a-b)\lesssim
             \Theta_k\big(C(2p-a-b)+C(2q-a-b)\big).                 \tag{5}
$$
这步不要求 $a,b$ 分离。若 $a,b$ 不同且其 $\Lambda_t/\Lambda_u$ 也超过同一阈值，可以对所得项再用 (5) 的另一侧，仍取原先 $t$ 作距离下界。若只有一侧须用 (5)，终点是两同号腿合并的一枚三点，按[无穷远三角](../drift/cone.md#小锥和两端)及 (4) 付 $H_t^C/\Theta_t$ 乘实际两个普通腿。两侧都合并时按 (4) 付平方。因每次 (5) 都伴随 $\Theta_k/\Theta_t\lesssim1/\Delta$，两侧未超过阈值的分离对则只损失 $H_t^C$，再用普通腿的相对可比，即得
$$
         C(p+q-a-b)\lesssim H_t^C\Phi(r,t)\Phi(u,t)M_G.
                                                                    \tag{6}
$$

## 用包络去掉局部对数

下面独立证明 (2)。首先同点真荷有
$$
            \sqrt{K(x-y)}+P(x-y)\lesssim B_{r(x,y)}.
$$
用轴值位置比较和[单端上界 (1)](../../embedding/association/residence-power.md#结论)即可。一侧合并时因此有
$$
            C(2p-a-b)\lesssim A_{pa}A_{pb}/\Theta_t.
$$
两侧合并时直接用 $K$。现在对一侧合并的三点，若 $\Delta=\Lambda_t/\Lambda_u$ 大于充分大的固定常数且 $u>1$，不妨令 $r(p,a)=t$。任一条实际二点改变一端 $d\le t/2$ 格时，变化至多 $C(d/t) A_t$，由[分离解析图 (1)](../../ward/flux/chart.md#结论)的二点情形。若
$$
                 G_{pa}\le C_* A_t/\Delta ,
$$
则 $G_{pb}\lesssim A_t/\Delta$，因为 $u/t\lesssim\Delta^{-1/\gamma}$。按无穷远三角得
$$
               C(2p-a-b)\lesssim B_t A_t/\Delta.
$$
否则取首个纪录 $k\ge u$，两端 $8k$ 范围内的二点均与 $G_{pa}$ 可比，且
$P(p-a)/G_{pa},P(p-b)/G_{pb}\lesssim\Delta/\Theta_t\lesssim \Delta^{-3}/\Theta_k$，满足裂腿单段的要求。用该段后付 $C\Theta_k B_t^2\lesssim A_t B_t/\Delta$。这里 $A_{pb}\asymp A_t$，证得 (2) 的一侧合并版。

最后两侧都分开时，记
$$
       \Delta=\max(1,\Lambda_t/\Lambda_r),\qquad
       \Delta'=\max(1,\Lambda_t/\Lambda_u).
$$
可交换两侧使 $\Delta\ge\Delta'$，并令 $r(p,a)=t$。$\Delta$ 有界时用 Wick。否则若 $G_{pa}\le C_* A_t/\Delta$，同样有 $G_{qa}\lesssim A_t/\Delta$。$\Delta'$ 大时还得 $G_{pb},G_{qb}\lesssim A_t/\Delta'$，所以 Wick 给出 (2)。若 $\Delta'$ 有界，则只用 $G_{pb}\lesssim A_{pb},G_{qb}\lesssim A_{qb}$，$A_{pa}\asymp A_{qa}\asymp A_t$，结论仍成立。剩下 $G_{pa}>C_* A_t/\Delta$，按上段的同一实二点变动界和单端上界，以 $a$ 为锚取得 (5)。对其中两项用刚证的一侧合并版，$A_{pb}\asymp A_{qb}$，且合并后的最小距离不小于原 $t$，故 (2) 成立。
