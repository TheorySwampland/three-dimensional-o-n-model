# 外侧偶极对穿层二点的相对误差

**研究推导，待复核。** 沿用[径向偶极](tower.md)中的 $G,A,K_I,P_I,s,R_i,u_i,v_i,W_i,\epsilon$。取两点 $p,a$ 在合格半径上，且相对 $I$ 都满足固定常数 $c_0>0$ 的分离
$$
    r(x,u_i),r(x,v_i)\ge c_0\max(s(x),R_i)
                         \qquad (x=p,a,\ i\in I).                 \tag{1}
$$
假设 $s(p)\le s(a)$，置
$$
        M=\{i\in I:64s(p)\le R_i\le s(a)/64\}.
$$
则当 $\epsilon\le\epsilon_0(c_0)$，
$$
   \boxed{\qquad K_I(p,a)=(1+O_{c_0}(\epsilon))K_M(p,a) .\qquad}    \tag{2}
$$
特别，令 $m=|M|$，有
$$
            c\,2^{-m}G_{pa}\le K_I(p,a)\le C\,2^mG_{pa}.            \tag{3}
$$
相反方向的结论用背景偶极全部反向。$p=a$ 允许。常数不随层数改变。

## 一段背景的两侧

若 $M\ne\varnothing$，则有两个数 $\tau,\widehat\tau\in[c2^{-m},C2^m]$，使任何合格半径的
$s(x)\le R_{\min M}/16,\ s(y)\ge16R_{\max M}$ 都满足
$$
             K_M(x,y)\asymp \tau A_y,\qquad
             K_M(y,x)\asymp \widehat\tau A_y .                    \tag{4}
$$
事实上，取 $s(w)=R_{\min M}/4$，比较 $x,x'$，
$$
   K_M(x',y)K_M(x,w)
       \le K_M(x,y)K_M(x',w)+F_M(x,x';y,w)
       \lesssim K_M(x,y) A_w
$$
由[三点在内的比较 (3)、(6)](tower.md)。左边 $K_M(x,w)\gtrsim A_w$。取 $s(w)=4R_{\max M}$ 再比较 $y,y'$，
$$
   K_M(x,y')K_M(w,y)
       \le K_M(x,y)K_M(w,y')+F_M(x,w;y,y')
       \lesssim K_M(x,y) A_{y'}
$$
由[三点在外的比较 (4)](tower.md)。左边 $K_M(w,y)\gtrsim A_y$。各自交换带撇与不带撇的点，得 (4) 第一项。整体换号得第二项。两数的粗界来自该文 (1)。

## 对共同背景展开一条路

令 $X=I\setminus M$。按半径将它分为 $X_-$ 和 $X_+$，前者取 $R_i<64s(p)$，后者取余下各层，必有 $R_i>s(a)/64$。若 $M$ 为空，取 $\tau=\widehat\tau=1$。置
$$
 U_i=\frac{\sqrt2 K_M(p,u_i)}{\sqrt{W_i}},\qquad
 V_i=\frac{\sqrt2 K_M(v_i,a)}{\sqrt{W_i}},\qquad
 D_{ij}=\frac{2\,1_{i\ne j}K_M(v_i,u_j)}{\sqrt{W_i W_j}}
                                  \quad(i,j\in X).
$$
则
$$
        |K_I(p,a)-K_M(p,a)|
                 \le \sum_{k\ge0}U^tD^kV .                       \tag{5}
$$
上界用 $P_M$ 作第二表，在差方向从 $p$ 抽取一条路。第一次配到 $a$ 时停下，配到 $u_i$ 时从 $v_i$ 继续。余下偶极与原分母之比由[同层比较 (5)](tower.md)控制，经过的每个 $i$ 只须付 $2/W_i$。下界改用两表 $P_M+p-a$ 和 $P_M+P_X$。从 $p$ 换向到 $a$ 给出 $K_I(p,a)$ 的主项，换向到 $v_i$ 给出
$$
       K_M(v_i,a)\,
       C(P_M+P_{X\setminus\{i\}}+p-u_i)/C(P_I).
$$
再将第二因子以 $P_M$ 为第二表，从 $p$ 抽到 $u_i$，正是同一族路的上界。右边把路的内部标签放宽为允许重复。

## 两段求和

令 $z=\sqrt{A_a/A_p}$。由半径间隔及滑动红外，
$$
 z\lesssim 2^{-5m},\qquad
 \|U_-\|_2\lesssim\sqrt{\epsilon A_p},\quad
 \|U_+\|_2\lesssim\tau\sqrt{\epsilon A_a},\quad
 \|V_-\|_2\lesssim\tau z\sqrt{\epsilon A_a},\quad
 \|V_+\|_2\lesssim\sqrt{\epsilon A_a}.
$$
确实 $(X_-,p)$ 与 $(X_+,a)$ 在 $M$ 的两侧，故用 (4) 与同侧比较。前一组对 $1/A_i$ 求和至多 $C/A_p$，后一组对 $A_i$ 求和至多 $C A_a$。空 $M$ 的情形同样用 (1) 及 $G_{xy}\lesssim A_{r(x,y)}$ 即可。

$D$ 的两个对角块中逐项有 $D_{ij}\lesssim\epsilon 2^{-5|i-j|}$。非对角块由 (4) 按平方和估计。按 $-,+$ 次序，各块算子范数给出的二阶矩阵逐项至多
$$
                 C\epsilon
                     \begin{pmatrix}
                        1 & \tau z\\
                        \widehat\tau z & 1
                     \end{pmatrix}.
$$
它的两条非对角项均为 $O(\epsilon)$，故 (5) 中几何级数的对角块范数有界，右上块范数至多 $C\epsilon\tau z$，左下块至多 $C\epsilon\widehat\tau z$。代入上面的四项，得到
$$
           |K_I(p,a)-K_M(p,a)|\lesssim \epsilon\tau A_a .
$$
其中左下项另含 $\tau\widehat\tau z^2\lesssim1$。非空 $M$ 时用 (4)，空表用 $G_{pa}\gtrsim A_a$，给出 (2)。再用[穿层二点 (1)](tower.md)即得 (3)。

## 改变一端

若 $s(p)\le s(q)\le s(a)/4$，三点满足 (1)，则
$$
          K_I(q,a)/K_I(p,a)\asymp_{k}1,\qquad
        k=\#\{i\in I:64s(p)\le R_i<64s(q)\}.
$$
用 (2) 去掉两端外的偶极。两个中间表只差至多 $k$ 个最内层，它们可用[最内一层的相对误差 (7)](tower.md)逐个去掉。共同表再用 (4) 比较。常数可取 $C2^k$。同理改变大半径端 $a$ 时，比较的是 $K_I(p,a)/A_a$，层数取改变的最外层数。
