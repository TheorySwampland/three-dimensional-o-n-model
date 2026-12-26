# 径向稀疏偶极背景下的三种四腿比较

**研究推导，待复核。** 三维临界自由 XY。沿用[四腿尺度比 (1)–(2)](signal.md)的真实格点记号 $A,\Theta,\Lambda,\Phi,r,C,G$。令 $s(x)=1+|x|_\infty$。称半径 $l$ 合格，若 $l=1$ 或在某个 $2^j$，$j\in\mathcal E$，的 $1/16$ 至 $16$ 倍间。合格半径有
$$
       G_{xy}\asymp A_l\quad(r(x,y)\asymp l),\qquad
       G_{xy}\gtrsim A_l\quad(r(x,y)\lesssim l).
$$
见[同一批纪录 (1)](slope.md)的普通历史、[轴值外推 (5)](ratio.md#定向两端)及位置比较。另有 $A_l/A_t\lesssim t/l$ 当 $l\ge t$。

取任意有限个半径 $R_i=2^{j_i}$，$j_i\in\mathcal E$，依次增加，相邻满足
$$
       R_{i+1}\ge1024R_i,\qquad
       \Lambda_{R_{i+1}}\ge 100\Lambda_{R_i}.
$$
在第 $i$ 层置一枚定向偶极 $D_i=v_i-u_i$，满足
$$
        R_i\le s(u_i),s(v_i)\le2R_i,\qquad
        W_i=G_{v_i u_i}\ge A_{R_i}/\epsilon ,
$$
其中 $0<\epsilon\le\epsilon_0$，$\epsilon_0$ 是模型常数。各向任取。任意子表 $I$ 上写
$$
 \begin{gathered}
    P_I=\sum_{i\in I} D_i,\qquad
    C_I(P)=C(P_I+P)/C(P_I),\qquad K_I(p,a)=C_I(p-a),\\
    F_I(p,q;a,b)=C_I(p+q-a-b),\qquad
    T_I(p,q;a,b)=F_I(p,q;a,b)/K_I(p,a).
 \end{gathered}
$$
以下 $A_x,\Lambda_x$ 在下标为点时取半径 $s(x)$，在下标为层号 $i$ 时取半径 $R_i$。实半径下标保持原意。

## 比较式

外加的点都取合格半径。相对于 $I$ 称 $s(x)\le R_{\min I}/4$ 为内点，$s(x)\ge4R_{\max I}$ 为外点。空表不加这些限制。记 $n=|I|$。

* 若 $p,a$ 都在内或都在外，则 $K_I(p,a)\asymp G_{pa}$。若 $p$ 内 $a$ 外且 $s(a)\ge4s(p)$，则
  $$
        c(1+C_*\epsilon)^{-n} A_a\le K_I(p,a)
                \le C(1+C_*\epsilon)^n A_a .                       \tag{1}
  $$
  实际上增加最内或最外一层时 $K_I(p,a)$ 的相对变化至多 $C_*\epsilon$。调小 $\epsilon_0$ 可设 $1+C_*\epsilon\le 2$。
* $p,q$ 内，$a,b$ 外，$L=\min(s(a),s(b))\ge4\max(s(p),s(q))$。置 $d=r(p,q),\,u=r(a,b)$。有
  $$
     T_I(p,q;a,b)\le C_0\,2^n A_b
                \frac{\Lambda_d}{\Lambda_L}\Phi(u,L).              \tag{2}
  $$
  若 $p=q$，可将 $\Lambda_d$ 改为 $\Lambda_t/\Theta_t$，任取 $1\le t\le L$ 且 $t\le R_i$ 对所有 $i\in I$ 成立。
* $p,q,b$ 内，$a$ 外，$4\max(s(p),s(q))\le s(b)\le s(a)/4$。有
  $$
        T_I(p,q;a,b)\le C_1 A_b \Lambda_d/\Lambda_b .               \tag{3}
  $$
  若 $p=q$，同样可将 $\Lambda_d$ 改为 $\Lambda_t/\Theta_t$，$1\le t\le s(b)$。
* $p$ 内，$q,a,b$ 外，$4s(p)\le s(q)\le L/4$。有
  $$
       T_I(p,q;a,b)\le C_1 A_b
                \frac{\Lambda_q}{\Lambda_L}\Phi(u,L).              \tag{4}
  $$

所有常数与层数无关。(3)–(4) 中三点在同一边，它们与穿过全部层的一条腿之比不付层数损失。整体换号也成立，只须将每个偶极反向。

## 同侧的两腿

先证明任意 $i\notin I$ 有
$$
      K_I(v_i,u_i)=(1+O(\epsilon^2))W_i .                          \tag{5}
$$
对 $|I|$ 归纳。依[开迹交换 (3)](../../large-charge/dipole.md#输入和交换)，以真空为第二份，从 $p$ 开始抽配对，若配到 $u_j$，下一次就从 $v_j$ 抽。第一次配到 $a$ 即停，保留所有未用偶极。对用过的子表 $J$ 按归纳假设付
$C(P_{I\setminus J})/C(P_I)\le\prod_{j\in J}(2/W_j)$。于是
$$
  K_I(p,a)-G_{pa}\le \sum_{k\ge0} U^t M^k V,
 \quad U_j=\frac{\sqrt2 G_{p u_j}}{\sqrt{W_j}},\quad
       V_j=\frac{\sqrt2 G_{v_j a}}{\sqrt{W_j}},\quad
       M_{jl}=\frac{2\,1_{j\ne l} G_{v_j u_l}}{\sqrt{W_j W_l}} .
$$
右边允许重复经过同一层，故仍是上界。由半径增长，
$M_{jl}\lesssim\epsilon 2^{-5|j-l|}$，上界至多 $2\|U\|_2\|V\|_2$。下界用 Ginibre 的 $K_I(p,a)+K_I(a,p)\ge2G_{pa}$ 及相反方向同一估计。

取 $p=v_i,a=u_i$，则
$$
 \|U\|_2^2+\|V\|_2^2\lesssim
   \epsilon\left(\sum_{j<i}\frac{A_i^2}{A_j}
                         +\sum_{j>i}A_j\right)
              \lesssim\epsilon A_i\le\epsilon^2W_i ,
$$
求和限于 $I$。得 (5)。$p,a$ 都在内时右端误差为 $O(\epsilon A_{\min I})$。都在外时为 $O(\epsilon A_p A_a/A_{\max I})$。两者均为 $O(\epsilon G_{pa})$。空表直接成立。

## 两份流保留同一个分母

固定任一共同背景 $P_J$，差方向消去其全部标签。[同一交换](../../large-charge/dipole.md#输入和交换)给
$$
 \begin{aligned}
   |K_J(p,a)K_J(q,b)-K_J(p,b)K_J(q,a)|&\le F_J(p,q;a,b),\\
   |F_J(p,q;a,b)-K_J(p,a)K_J(q,b)|&\le K_J(p,b)K_J(q,a).
 \end{aligned}                                                     \tag{6}
$$
三个量中的每项均至多另两项之和。对 $I=J\cup\{i\}, i\notin J$ 用第二行即得
$$
    \left|\frac{K_I(p,a)}{K_J(p,a)}-1\right|
      \le\frac{K_J(p,u_i)K_J(v_i,a)}
                    {K_J(p,a) K_J(v_i,u_i)}.                      \tag{7}
$$
另一条关键式是
$$
  T_I(p,q;a,b)\le T_J(p,q;a,b)+
       T_J(p,q;a,u_i)\frac{F_J(p,v_i;a,b)}{F_J(p,v_i;a,u_i)}.       \tag{8}
$$
用两份 $P_J+p+q+v_i-a-b-u_i$ 和 $P_J+p-a$，在差方向将 $v_i$ 换向至 $u_i$ 或 $b$，再除以
$C(P_J)^2 K_J(p,a)F_J(p,v_i;a,u_i)$ 即得。第一项的系数恰为一。第二项的分母还满足
$$
         F_J(p,v_i;a,u_i)=K_I(p,a)K_J(v_i,u_i).
$$

## 穿层比较的同时归纳

空表由合格半径及[两侧四腿 (2)](signal.md)得到。重复端的替换用
$\Theta_l/\Theta_t\gtrsim(\Lambda_l/\Lambda_t)^4$ 对 $l\ge t$。固定 $C_0$ 足够覆盖 (2) 的空表，$C_1$ 取 (3)–(4) 空表所需常数的两倍。

先证 (1)。若 $i=\max I$，希望在 $J=I\setminus\{i\}$ 上有
$$
                  K_J(p,u_i)\lesssim K_J(p,a) A_i/A_a .
$$
空 $J$ 直接成立。否则选点 $w$ 满足 $s(w)=8R_{\max J}$。由 (6) 第一行及 (4) 归纳，
$$
    K_J(p,u_i)K_J(w,a)\le K_J(p,a)K_J(w,u_i)
                    +C_1 K_J(p,a)A_{u_i}
$$
（右边可增大一个固定倍数）。后两外点的比较 $K_J(w,a)\asymp A_a$ 与 $K_J(w,u_i)\asymp A_i$ 给出所需结论。再用 $K_J(v_i,a)\lesssim A_a$ 及 (5)，得 (7) 右侧至多 $C\epsilon$。

若 $i=\min I$ 且 $J$ 非空，改选 $s(w)=R_{\min J}/8$，用 (3) 于 $p,v_i;a,w$。则
$$
       K_J(p,w)K_J(v_i,a)\lesssim K_J(p,a) A_w ,
$$
而 $K_J(p,w)\asymp A_w$，$K_J(p,u_i)\lesssim A_i$。空 $J$ 仍直接成立。(7) 给出同一结论。常数仅用到 $C_1$ 和模型常数。固定 $C_*$ 充分大并缩小 $\epsilon_0$，即可同时保证 (1) 的上下界。特别在以下各步，
$$
               F_J(p,v_i;a,u_i)\gtrsim K_J(p,a)W_i .               \tag{9}
$$

在 (2) 中取 $i=\min I$ 使用 (8)。其误差第一因子按 (3) 归纳至多 $C C_1 A_i\Lambda_d/\Lambda_i$，第二因子的分子按 (2) 归纳至多
$$
       C C_0 2^{n-1} K_J(p,a) A_b
                       \frac{\Lambda_i}{\Lambda_L}\Phi(u,L).
$$
合用 (9) 即得误差不超过 (2) 右端的一半，只须 $C C_1\epsilon$ 充分小。重复端替换只在第一因子及主项使用，所选 $t$ 满足它们的条件。

在 (3) 中取 $i=\max I$。误差第一因子按 (2) 归纳至多
$C C_0 2^{n-1} A_i\Lambda_d/\Lambda_i$，也允许所述替换。对第二个分子用 (6) 第二行、同侧比较和 (1) 的两向形式，
$$
   \frac{F_J(p,v_i;a,b)}{K_J(p,a)}\le
       K_J(v_i,b)+\frac{K_J(p,b) K_J(v_i,a)}{K_J(p,a)}
                     \lesssim 2^{n-1} A_b .
$$
若 $J$ 为空，所用 $s(v_i)\ge4s(b)$、$s(a)\ge2s(v_i)$ 足以作普通比较。总误差至多
$$
       C C_0\epsilon\,4^{n-1}
           \frac{\Lambda_b}{\Lambda_i}\ A_b\frac{\Lambda_d}{\Lambda_b}
         \le C C_0\epsilon\,(4/100)^{n-1}\ A_b\frac{\Lambda_d}{\Lambda_b}.
$$

在 (4) 中取 $i=\min I$。这次按 (6) 和 (1) 估计第一因子，
$$
     T_J(p,q;a,u_i)\le K_J(q,u_i)+
              \frac{K_J(p,u_i) K_J(q,a)}{K_J(p,a)}
                         \lesssim 2^{n-1} A_i .
$$
第二个分子同 (2) 的归纳步。因此总误差至多
$$
       C C_0 \epsilon\,4^{n-1}
           \frac{\Lambda_i}{\Lambda_q}\ A_b\frac{\Lambda_q}{\Lambda_L}
                           \Phi(u,L)
        \le C C_0\epsilon\,(4/100)^{n-1}\ A_b\frac{\Lambda_q}{\Lambda_L}
                           \Phi(u,L).
$$
最后两步每次把系数为一的主项继续展开，直至空表。两列几何级数都可用 $C_1$ 留出的另一半支付。这就完成了同时归纳。

这里保留了 $K_I$ 本身作为分母。(1) 的粗上界若对许多跨层配对逐一相乘，仍可能付出层数的平方次幂。也还没有处理外加点落在偶极之间的所有位置关系。
