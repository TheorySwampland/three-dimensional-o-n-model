# 四分量负轴的下界和带真空权的一层时间

**研究推导，待复核。** 用[交替转动两组壳](twist.md#结论)的三维最近邻四分量零场单位球面、偶周期磁化率端点同温周期热力学极限、W、宽二荷纪录、向外幂和有效尺度初表 $q$。仍令 $v$ 为 $n$ 个合格壳的正势之和，$U=\alpha G$，$K=\sqrt v\,U\sqrt v$。用 $B$ 为实际终点，$\chi$ 为非负终点权，$\ell=L(v(\cdot-B))$，$l_\gamma=L_\gamma(v(\cdot-B))$。在联合极限中有
$$
      C_0(t)=\prod_\gamma b_0(t l_\gamma),\qquad
      b_0(x)=\tfrac12(\cosh x+\cos x),\qquad
      D_0(t)=-\tfrac12\log\det(I-(tK)^4).
$$
$R_H(-t)$ 为同一页的参考首铃式。

## 不改首轴的另一份谱

对 $a\ge0$，令 $T_a$ 为四个根组成的对角阵，
$$
                     z^4-a z-(1+a)=0 ,
$$
首元总取 $-1$。写
$$
       b_a(x)=\tfrac14\operatorname{tr}e^{x T_a},\quad
            C_a(t)=\prod_\gamma b_a(t l_\gamma),\qquad
       D_a(t)=\tfrac12\sum_{j\ge3}\frac{t^j}j
                    \operatorname{tr}(T_a^j)\operatorname{tr}(K^j).
$$
则对某个与 $n$ 无关的 $t_0>0$，$0\le t<t_0$，
$$
  \boxed{\quad
      R_H(-t)e^{2D_0(t)-D_{20}(t)}
           \le \mathbb E_\chi e^{-t\ell}
           \le R_H(-t)e^{D_0(t)-c n t^4}.
      \quad}                                                       \tag{1}
$$
上界仍是[两份负轴剂量](twist.md#用两份负轴剂量)。下界的对数损失至多 $C n t^3$。这里 $T_{20}$ 取 $(-1,3,-1+\mathrm i\sqrt6,-1-\mathrm i\sqrt6)$，后三轴中只有两根非实。

令 $p_j=\operatorname{tr}(T_a^j)/4$。由根式有
$$
    p_0=1,\quad p_1=p_2=0,\quad p_3=3a/4,\quad
                     p_j=a p_{j-3}+(1+a)p_{j-4}\quad(j\ge4).
$$
因此 $p_j\ge0$，且 $a=20$ 时 $p_{4h}\ge21^h$。在 $b_0^2$ 中只有四的倍数项，第 $4h$ 阶导数至多 $2^{4h}$，所以 $b_0(x)^2\le b_{20}(x)$ 对 $x\ge0$ 成立。

对 $a=0,20$，均有
$$
           \mathbb E_\chi[e^{-t\ell} C_a(t)]=R_H(-t)e^{D_a(t)}.      \tag{2}
$$
确实同[单位根的系数传递](../fock/unity.md#逐阶公式)，只将非空圈块的系数改成 $p_j$。三次以下消失，固定阶由[等高上界](../fock/height.md#非负标记表)控制，[弱首行](total.md#物理矩)及[全混色真空](../fock/palette.md#结论)给 Wick 展开。为证绝对收敛，先以正的最大实根代替首元，$a=20$ 时为三。此时所有项非负，参考开链在 $3t\|K\|<1$ 时收敛，真空同理，因为 $\operatorname{tr}(K^3)\le Cn$，$0\le p_j\le3^j$。再将首元换回 $-1$ 即得 (2)。以 $e^{-t\ell}$ 为权作 Cauchy，
$$
        [R_H(-t)e^{D_0(t)}]^2
                 \le \mathbb E_\chi e^{-t\ell}\,R_H(-t)e^{D_{20}(t)} .
$$
这证明了所需下界。参考值为零时下界平凡。

把 $\mathbb E_\chi$ 以其质量归一成概率 $\mathbb P$，假设质量有固定正底。由[参考壳的对数展开](../forecast/variance.md#结论)，真实时间的负轴满足
$$
        \log\mathbb E_{\mathbb P} e^{-t(\ell-n)}
                     = \tfrac12 V_n t^2 + O(t+n t^3),              \tag{3}
$$
这里 $V_n$ 是参考方差。特别若 $V_n\asymp n$，例如各层都在夹角至多 $\pi/3$ 的共同锥内，则任意 $\sqrt n\ll a_n\ll n$ 都有
$$
       \lim_{n\to\infty}\frac{V_n}{a_n^2}
                    \log\mathbb P\{\ell\le n-a_n\}=-\tfrac12 .      \tag{4}
$$
先在每份几何取格距极限，才让 $n$ 增长。确实取 $t=u a_n/V_n$，对任意固定 $u>0$，(3) 左边乘 $V_n/a_n^2$ 趋于 $u^2/2$。$u=1$ 给上界。对 $u=1+\eta$ 按 $e^{t(n-\ell)}$ 倾斜，在 $u\pm\eta/2$ 两处作指数比较，知 $(n-\ell)/a_n\in[1,1+2\eta]$ 的倾斜概率趋一。还原后得到下极限至少 $u^2/2-u(1+2\eta)$，再令 $\eta\downarrow0$。

## 按两份因子同时倾斜

在 $R_H(-t)>0$ 时，定义
$$
          d\widehat{\mathbb P}_t
             =\frac{\chi(B)e^{-t\ell}C_0(t)}
                         {R_H(-t)e^{D_0(t)}}\,d\mathbb P_{\rm joint},
$$
其中 $\mathbb P_{\rm joint}$ 是弱桥及余图无色圈的联合聚点。令 $l_{\gamma i}$ 为一圈在第 $i$ 层的时间，势只取 $w_i(\cdot-B)$。存在 $c_1,C$ 与 $n$、$i$ 和弱端无关，使
$$
 \boxed{\qquad
       \widehat{\mathbb E}_t
           \exp\left(c_1\sum_\gamma
                   \min\{l_{\gamma i}^3,l_{\gamma i}\}\right)
                                      \le C,\qquad 0\le t<t_0 .
      \qquad}                                                       \tag{5}
$$
特别地，按同一份负轴倾斜后，每层的 $\sum_\gamma l_{\gamma i}^k$ 对所有固定 $k\ge3$ 仍有任意固定阶矩上界。这里的倾斜含全部壳上的四次单位根真空权，不要求真实桥被倾斜的概率有统一正底。

取固定小 $u>0$，限制 $0\le t\le u$。其余各层用原矩阵 $A$，仅在第 $i$ 层改用 $B'$，
$$
 \begin{aligned}
    A&=\operatorname{diag}(-t,t,\mathrm i t,-\mathrm i t),\\
    B'&=\operatorname{diag}(-t,t+u,-u/2-\mathrm i d,-u/2+\mathrm i d),
                 \qquad d=\sqrt{t^2+tu+3u^2/4}.
 \end{aligned}
$$
两阵的一次、二次迹均为零，$\operatorname{tr}(AB')=t(2t+u+2d)\ge0$。它们在首轴上没有差别。

对一枚圈写 $X=t l_\gamma$，$y=u l_{\gamma i}$，$a=l_{\gamma i}$，则新旧因子之比为
$$
   \frac{e^{-X}+e^{X+y}+2e^{-y/2}\cos(X-(t+d)a)}
        {e^{-X}+e^X+2\cos X}
                \ \ge\ \exp(c\min\{y^3,y\}) .                       \tag{6}
$$
给出逐圈证明。若 $X\ge\pi$，余弦项差的绝对值至多 $y+2(t+d)a\le7y$，其余正差为 $e^X(e^y-1)$。分母至多 $4e^X$，故成立。若 $X\le\pi$，余弦新自变量的模至多 $\max(X,d a)$。在 $[0,\pi]$ 内向零移动时余弦不减，向外移动则用 $|\sin z|\le z$。故余弦本身的下降至多
$$
              \tfrac12(d^2a^2-X^2)_+\le\tfrac12(Xy+3y^2/4).
$$
将分子减分母再乘 $e^{y/2}$，所得至少为
$$
   e^X(e^{3y/2}-e^{y/2})-2(e^{y/2}-1)-Xy-3y^2/4
                    \ \ge\ e^{3y/2}-3e^{y/2}+2-3y^2/4 .
$$
最右端从 $y^3/2$ 开始且以后系数皆正，大 $y$ 时与 $e^{3y/2}$ 同阶。用 $X\le\pi$ 即得 (6)。

按[两块势的完整读数 (4)](twist.md#固定两块势后的极限)，新乘子记为 $C_*(t,u)$，则
$$
       \mathbb E_\chi[e^{-t\ell}C_*(t,u)]
                             =R_H(-t)\exp D_*(t,u).
$$
具体用该处的矩阵场 $A,B'$，已含剂量。固定 $n$ 时第 $i$ 层与其余支撑有正间隔。非空二次只跨区，余下的跨区二访乘子是
$\exp(\operatorname{tr}(AB')D/4)\ge1$，$D$ 为所引处未归入可见编号的两访量。各阶按模以 $C u$ 代替剂量即可逐项使用同页 (5)，故可取与 $n$ 无关的小 $u$ 使绝对收敛。由 (6)，在该共同聚点上
$$
 C_*(t,u)\ \ge\ C_0(t)\,
       \exp\left(c u^3\sum_\gamma
                     \min\{l_{\gamma i}^3,l_{\gamma i}\}\right).
$$

最后 $|D_*(t,u)-D_0(t)|\lesssim u^2$ 一致。确实两次只用第 $i$ 层同其它层相接，按[壳间平方和](../frame/ring.md#壳算子)至多付 $C u^2$。次数 $k\ge3$ 时，至少有一枚标记在第 $i$ 层才有差。用循环移位固定这一枚，至多付 $k$ 倍。按所引处的块界，每一条边付 $C2^{-|j-j'|/2}$ 的三阶 Schatten 范数，三条边取三阶，其余用算子范数。固定一个端点的层号后，其余层号合计至多 $(C u)^k$，无需再付 $n$。按迹级数求和即证。于是对上述不等式乘 $e^{-t\ell}$ 并除以 (2) 即得 (5)。该式只在每层单独使用，没有将一圈各层的贡献视为独立。

## 首轴为正时

同一实验也直接给[双侧中偏差](../forecast/moderate.md#结论)的正轴对数上界与下界，且可把两侧误差都取为 $O(t+n t^3)$。具体地，置
$$
          T_+=\operatorname{diag}(1,3,-2+3\mathrm i,-2-3\mathrm i),
        \qquad b_+(x)=\tfrac14(e^x+e^{3x}+2e^{-2x}\cos(3x)).
$$
$\operatorname{tr}T_+=\operatorname{tr}T_+^2=0$，令 $D_+$ 以这个矩阵代入 $D_a$ 的迹级数。则
$$
        R_H(t)e^{2D_0(t)-D_+(t)}
               \le\mathbb E_\chi e^{t\ell}
               \le R_H(t)e^{D_0(t)} .                               \tag{7}
$$
这里 $R_H(t)$ 按[参考读数](../forecast/variance.md#结论)的小正参数级数取值。

事实上 $b_+(x)\ge b_0(x)^2$ 于 $x\ge0$。将两边乘 $4e^{2x}$，左端用 $\cos(3x)\ge1-9x^2/2$，只须
$$
             e^{3x}+e^{5x}+2-9x^2\ge 4 e^{2x} b_0(x)^2 .
$$
在零处前面零、一、二次导数相等。三至六次时右边的导数为
$4(2^j+2\binom j4 2^{j-4})$，不超过 $3^j+5^j$。从七次起右端按 $4e^{4x}$ 的相应系数支付，$4\cdot4^j\le5^j$。

虽 $b_+$ 的第四次系数为负，仍可在极限律求和。逐个圈的绝对级数至多 $1+\sum_{j\ge3}(4t l_\gamma)^j/j!$，如[有序圈的估计 (5)](twist.md#固定两块势后的极限)，用矩阵 $\operatorname{diag}(1,\omega,\omega^2,0)$ 在 $16t$ 的非负级数支付足够，首轴读 $16t$ 也盖过 $t$。故缩小 $t_0$ 后，在 (2) 左右同时把 $-t$ 的首轴换成 $t$、余下的 $b_a,D_a$ 换成 $b_+,D_+$ 即得等式。再用 Cauchy 得第一侧，后一侧仍由 $b_0\ge1$。由 $D_+(t)=O(nt^3)$，(3) 和 (4) 均可换成正轴版本。

## 层数与剂量一起改变

在 $\mathbb E_\chi 1$ 有统一正底时，还有一个保留参考三次项的区间。对 $0<t<t_0$，
$$
    \boxed{\qquad
    \log\frac{\mathbb E_\chi e^{-t\ell}}{R_H(-t)}
       \ \ge\
       D_0(t)-C n t^4(1+n t^2)^3 .
    \qquad}                                                        \tag{8}
$$
配合 (1)，两边相差的量在 $n^3 t^7\to0$ 时是 $o(n t^3)$。这一步只对负实轴使用。

按 (5) 的带权概率，只须上控 $\widehat{\mathbb E}_t\sum l_\gamma^4$。确实
$$
       \log\frac{\mathbb E_\chi e^{-t\ell}}{R_H(-t)e^{D_0(t)}}
          =\log\widehat{\mathbb E}_t C_0(t)^{-1}
          \ge -\widehat{\mathbb E}_t\log C_0(t)
          \ge - C t^4\widehat{\mathbb E}_t\sum_\gamma l_\gamma^4 .
$$
仍用原来乘 $\chi$ 后归一的概率 $\mathbb P$。给 $i_1\le i_2\le i_3\le i_4$，置 $Z=\sum_\gamma\prod_{a=1}^4 l_{\gamma i_a}$。由 (5) 及 Hölder 有 $\widehat{\mathbb E}_t Z\le C$。[末图上跨远壳的估计](../forecast/normal.md#末图上的圈不能同时在许多远隔的壳上花时间)另给
$\|Z\|_{L^2(\mathbb P)}\lesssim e^{-c(i_4-i_1)}$。在原律下使用这一估计，不对倾斜后的末图假设同一衰减。

因 $b_0(x)^2\le b_0(2x)$，由 (2) 和参考对数展开，
$$
          \widehat{\mathbb E}_t Z
      \le \|Z\|_{L^2(\mathbb P)}
          \frac{[\mathbb E_\chi 1\cdot R_H(-2t)e^{D_0(2t)}]^{1/2}}
                     {R_H(-t)e^{D_0(t)}}
      \lesssim e^{C n t^2-c(i_4-i_1)} .
$$
第一项的逐圈比较由 $b_0$ 中的四次倍数项及二项式和立即得出。合并两个界，跨度 $d$ 的四元组至多 $C n (1+d)^2$ 个，故
$$
      \widehat{\mathbb E}_t\sum_\gamma l_\gamma^4
          \lesssim n\sum_{d\ge0}(1+d)^2\min(1,e^{C n t^2-cd})
          \lesssim n(1+n t^2)^3 ,
$$
即得 (8)。

## 在连续一段壳上一起增大余轴

(8) 的三次幂还可降到三分之一次幂。存在与 $n,t$ 无关的常数 $C$ 使
$$
    \boxed{\qquad
       \left|\log\frac{\mathbb E_\chi e^{-t\ell}}{R_H(-t)}\right|
              \le C n t^4 (1+n t^2)^{1/3}\qquad(0<t<t_0).
         \qquad}                                                    \tag{9}
$$
因此只须 $nt^5\to0$，这个误差就是 $o(nt^3)$。仍假定终点权的质量有统一正底。

先取任意连续 $d$ 层的指标集 $J$，写 $l_{\gamma J}=\sum_{i\in J}l_{\gamma i}$。在 (5) 的最后一段检验中，仅把改用 $B'$ 的范围由第 $i$ 层改成整个 $J$，允许 $t\le u\le u_0$，$u_0$ 为固定小数。于是
$$
         \widehat{\mathbb E}_t
           \exp\left(c\sum_\gamma
               \min\{(u l_{\gamma J})^3,u l_{\gamma J}\}\right)
                                \le e^{C(u^2+d u^3)} .              \tag{10}
$$
确实 (6) 按每圈的两份剂量读，常数只用 $t/u\le1$，小的固定 $u_0$ 保证共同开盘。二次交叉项只在 $J$ 与外侧间出现，所付层间费用
$\sum_{i\in J,j\notin J}2^{-|i-j|}$ 由两端的几何级数和一致控制。三次以上至少有一个指标在 $J$，固定这个指标后按前述壳间算子求和，再付 $d$ 种层号。因此真空对数差至多是 (10) 右边的指数。

若 $d t^3\le u_0^3$，取 $u=u_0 d^{-1/3}$。对 $u l_{\gamma J}\le1$ 用三次和上控四次和，其余用一次和的四次幂，得
$$
                      \widehat{\mathbb E}_t\sum_\gamma l_{\gamma J}^4
                                                    \lesssim d^{4/3}.
$$
现取 $d_*=\lceil C'(1+n t^2)\rceil$，$C'$ 充分大。(8) 末段的四元组费用在跨度超过 $d_*$ 时总共至多 $C n$。若 $2 d_* t^3\le u_0^3$，把全体壳按 $d_*$ 个一组分成连续组，最后一组可缩短。跨度至多 $d_*$ 的四元组都在相邻两组的并中。对各并用上式，总共至多 $C n d_*^{1/3}$。若 $n\le d_*$ 则只用一次全段界即可。故 (8) 中的 Jensen 步给出 (9) 的下侧。若 $2d_* t^3>u_0^3$，则 $t(1+n t^2)^{1/3}$ 有固定正底，(1) 中 $C n t^3$ 的费用已经足够。上侧在两种情形均用 (1) 即可。
