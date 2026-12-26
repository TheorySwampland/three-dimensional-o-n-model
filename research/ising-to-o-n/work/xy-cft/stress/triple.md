# 四个带背景的三荷比较

**条件定理，研究推导待复核。** 三维零场自由 XY，取 $\beta_\chi$，假设[非零全格距磁场极限](../normalization.md)。令 $C(P)=E[z^P]$，$z_x=e^{i\theta_x}$，$x$ 也表示位于 $x$ 的单位正标签。此处全用轴向单位
$$
 g_l=C(0-le_1),\qquad b_l=\sqrt{C(2\cdot0-2le_1)},\qquad
 d_l=b_l/g_l,\qquad k_3(l)=C(3\cdot0-3le_1),\quad
             \gamma_l=\frac{\sqrt{k_3(l)g_l}}{b_l^2}\le1 .
$$
末式用[背景反向核](../../switch/background.md#定理)。$g,b,d$ 分别正规变化于 $-2\Delta,-D_2,-\alpha$，$\alpha>0$，见[真二荷识别](../pole/harmonic.md)。本页不要求三荷有倍增或正则变化，也不预设 $\gamma$ 趋零。构造只用**每块一枚**辅助偶极，目标是在任意长链上控制指定三荷根。

## 记号

用[共同背景](background.md#目的和规模)的线形块几何，块间距离与 $D_{ij}=|i-j| L$ 可比。每个块用两个指定位置 $x_i,v_i$，相距 $r=\lfloor c_0 L\rfloor$，$c_0$ 固定充分小，$L$ 大。不同块也可选其它位置，只要满足块间距离要求。写
$$
 a=g_L,\quad A=g_r,\quad d=d_r,\quad
 h_{ij}=g_{D_{ij}}\ (i\ne j),\qquad h_{ii}=A .
$$
背景 $Q$ 在有限个不同块 $t$ 各放一枚 $p_t-m_t$，即 $\pm(x_t-v_t)$。除特别说明外，写出的块都在背景外。使用 $C_Q(P)=C(Q+P)/C(Q)$ 及[带背景 Wick 界 (1)](background.md#目的和规模)。为免 $c_0$ 的选择循环，以下无下标的常数先取为与小比例 $c_0$ 无关，终末的算子应用再固定 $c_0$。用到
$$
 \begin{gathered}
 \sum_{t\ne i} h_{it}\lesssim a,\qquad
 \sum_{t\notin\{i,j\}} h_{it}h_{tj}\lesssim a h_{ij},
          \qquad h_{it}h_{tj}\lesssim A h_{ij}.
                                                                    \tag{1}
 \end{gathered}
$$
给定两个充分小的固定常数 $c_*,\delta>0$，令
$$
        \Gamma_r=\sup_{l\ge1,\ l\ge c_*r}
                    \min(1,(r/l)^\delta)\,\gamma_l .
$$
它只看半径至少为 $r$ 固定比例的实际三荷比。

## 普通补腿与两个分母

有如下比较，$i\ne j$，$\ell\ne i$ 可等于 $j$，
$$
 \begin{aligned}
   C_Q(2x_i-v_i-x_j)&\asymp d A h_{ij},\\
   C_Q(2x_i-v_i-2x_j+v_\ell)&\lesssim d^2 A h_{ij}h_{j\ell},\\
   C_Q(2x_i-v_i-2x_j+v_j)&\asymp d^2 A^2 h_{ij}.
 \end{aligned}                                                       \tag{2}
$$
还可把异块普通腿 $x_j$ 换成该块其它位置。

先列一个通用的比值式。设 $P=R+u-v$，在已有背景上添第 $t$ 块的 $Q_t=p_t-m_t$，则
$$
 \left|
   \frac{C_{Q+Q_t}(P)}{C_{Q+Q_t}(R)}
       -\frac{C_Q(P)}{C_Q(R)}
 \right|
 \le
 \frac{ C_Q(R+u-m_t) C_Q(R+p_t-v)}
        { C_Q(R) C_Q(R+Q_t)} .
                                                                    \tag{3}
$$
在两种次序的[差方向交换](../../large-charge/dipole.md#输入和交换)中冻结 $Q+R$，从 $u$ 出发，直接项之外都只剩右边的同一乘积。故有绝对值。涉及的分母下界将依次给出。

第一行的上界是[单近对 (4)](background.md#带一枚和两枚近对的比值)。空背景下的下界由[裂腿下界](../pole/lattice.md#结论)或[一访三角](../drift/cone.md#小锥和两端)给出，$\sup_{l\ge L}d_l/d_r$ 可取充分小。在 (3) 中取 $R=x_i-x_j$，$u=x_i,v=v_i$。由单近对及普通 Wick，分子两项分别至多为
$$
    C d h_{ij}h_{it},\qquad
                 C(A h_{jt}+h_{ij}h_{it})\lesssim A h_{jt}.
$$
分母由[普通腿 (3)](background.md#背景的分母与普通腿)至少为 $c A h_{ij}^2$。按 (1) 逐次加背景，比值的总变差至多 $C d a$，而空背景比值至少为 $c d A$，故第一行成立。

同样由 (3) 取 $R=x_i-x_j,\ u=x_i,v=x_j$ 得
$$
         C_Q(2x_i-2x_j)\lesssim
                   (d_{D_{ij}}^2+d^2 a/A) h_{ij}^2 .                \tag{4}
$$
即在[背景望远镜 (6)](background.md#带一枚和两枚近对的比值)中保留未加背景的真二荷项。将 (2) 第二行的荷表与 $x_i-x_j$ 交换，得到
$$
 \begin{aligned}
 &C_Q(2x_i-v_i-2x_j+v_\ell)\, C_Q(x_i-x_j)\\
 &\quad\le C_Q(2x_i-2x_j) C_Q(x_i-v_i-x_j+v_\ell)
        +C_Q(2x_i-v_i-x_j) C_Q(x_i-2x_j+v_\ell).
 \end{aligned}
$$
第一项中普通四点至多为 $C A h_{j\ell}$，第二项用两次单近对，得 (2) 第二行。反向用右边第二个乘积与左边作同一比较，差至多为右边第一项。取 $\ell=j$，第一项因 (4) 及 $a/A,\sup_{l\ge L}d_l/d_r$ 可任意小而被第二项下界吸收。这证明最后一行。

## 一枚三荷根

先取 $j,k$ 异于 $i$，允许 $j=k$。$y_j,y_k$ 为相应块中的任意位置。则
$$
 \begin{aligned}
 C_Q(3x_i-v_i-y_j-y_k)
      &\lesssim \Gamma_r d^2 A h_{ij}h_{ik},\\
 C_Q(3x_i-v_i-2x_j)
      &\lesssim \Gamma_r^\tau d^3 A h_{ij}^2
                         \qquad\text{某个 }0<\tau<1 .
 \end{aligned}                                                       \tag{5}
$$
首行也允许将 $v_i$ 改成第三个外块的一枚普通腿，$A$ 换成相应的 $h$。

先作空背景。对距 $x_i$ 为 $r$ 和 $2r$ 的两个指定辅助点 $p,q$，取同一方向，负腿 $y$ 在位置 $v_i$ 或块 $j$。有
$$
               C(3x_i-p-q-y)\lesssim
                   \Gamma_r b_r^2\, g_{|y-x_i|}.
$$
距离与 $r$ 可比时直接用[三荷三腿 (1)](../virial/third.md#三枚方向任意的负腿)。距离更大时用[有限远端的望远镜](../virial/third.md#有限远端的望远镜)。该式写在二幂和轴向负腿，证明逐次将给定的 $r,2r$ 变成 $2r,4r$，至 $2^j r$ 与 $|y-x_i|$ 可比即止。对一般方向所有包含 $y$ 的普通二点上界仍为 $C g_{|y-x_i|}$，末步用同一三荷三腿界。因为 $d$ 有严格负指数，取 $\delta<\alpha/2$，该处的
$\sum_{t=2^j r} (d_t/d_r)\gamma_{t^-}\lesssim\Gamma_r$，只须将 $c_*$ 取得足够小。

再与 $2x_i-p-q$ 交换，从第三枚根腿出发，落在任一原负腿时，得到刚证的三荷读数和其它两负腿对同点二荷的配对。后者至多为 $C d$ 乘两段相应的 $g$，而 $C(2x_i-p-q)\gtrsim d A^2$。这给首行的无背景版，包括第三腿也在外块的情形。

有背景时先同真空交换，同时抽取三枚正根腿及它们的伙伴。伙伴若为某个 $m_t$，在剩余表中打开该偶极，留下 $p_t$ 及一个尚未接上的原负腿。至多打开三枚不同偶极，余背景用普通 Wick。于是付出的新段均为 $h_{it}h_{tl}/A$，$l$ 是最后接上的块，可为 $i$；每个打开的偶极分母用普通腿比较。按 (1) 求和可将每段压回 $C h_{il}$，和[一近对抽取](background.md#带一枚和两枚近对的比值)相同。空背景的三荷根始终带有 $\Gamma_r d^2$。这证明首行。

为保留第二行中同点负双荷的额外 $d$，先在空背景写 $D=D_{ij}$。有两个上界
$$
 C(3x_i-v_i-2x_j)
       \lesssim\min\{b_r b_D^2,\ \Gamma_r b_r^2 b_D\}.              \tag{6}
$$
第一项与 $x_i-x_j$ 交换，得到两个 $C(2x_i-2x_j) C(2x_i-v_i-x_j)$，除以普通二点即可。第二项把两端分别反射。靠近 $x_i$ 的镜面留有 $r$ 的固定比例余隙，按[三荷带反号普通腿的反射 (3)](../virial/third.md#两枚同点负腿及反射平方)，根端范数至多为 $C\sqrt{k_3(r^-)}\sqrt{g_r}\lesssim\Gamma_r b_r^2$；负双荷一端留 $D$ 的固定比例余隙，付 $C b_D$。$r^-$ 取该文所需的固定小比例。

对 (6) 除以 $d^3 A h_{ij}^2$。第一项为 $(d_D/d_r)^2\lesssim(r/D)^\alpha$，第二项至多 $C\Gamma_r(D/r)^K$，$K$ 固定。取足够小的 $\tau>0$ 作几何插值，得第二行的空背景式。再以 (3) 加入背景，取 $R=2x_i-v_i-x_j,\ u=x_i,v=x_j$。两分子分别由 (5) 首行和 (2) 第二行控制，分母由 (2) 第一行至少为 $c d^2 A^3 h_{ij}^2$。每步给
$$
       \frac{C\Gamma_r d^2 A h_{ij}h_{it}
                            \ d^2 A h_{ij}h_{jt}}
            {d^2 A^3 h_{ij}^2}
            \le C\Gamma_r d^2 h_{it}h_{tj}/A.
$$
求和后乘回 (2) 第一行，得 (5) 末行。

## 三荷带一枚异块补腿

当 $i,j,k$ 互异，$\ell=j$ 或 $k$ 时，有
$$
 C_Q(3x_i-v_i-2x_j-x_k+v_\ell)
    \lesssim \Gamma_r^\tau d^3 A^2 h_{ij}
                     \begin{cases}
                       h_{ik},&\ell=j,\\
                       h_{ij}+h_{ik},&\ell=k .
                     \end{cases}                                    \tag{7}
$$
与 $R=2x_i-v_i-x_j$ 作同背景交换，差表是 $x_i-x_j-x_k+v_\ell$，得到的两个乘积为
$$
 \begin{aligned}
    C_Q(3x_i-v_i-x_j-x_k)&\, C_Q(2x_i-v_i-2x_j+v_\ell),\\
    C_Q(3x_i-v_i-2x_j)&\, C_Q(2x_i-v_i-x_j-x_k+v_\ell).
 \end{aligned}
$$
第一行由 (5) 和 (2) 即够。第二行首因子用 (5) 末行，余因子先抽双荷再配普通腿，费用至多
$$
      C d\big(A h_{ij} h_{k\ell}
               + A h_{ik} h_{j\ell}+h_{ij}h_{ik} h_{i\ell}\big).
$$
这仍是先同真空交换、打开至多两个背景偶极再用 (1)，在 $v_\ell$ 和 $x_\ell$ 互配时用它们的指定间距 $r$。当 $\ell=j$ 时，括号由 (1) 至多 $C A^2 h_{ik}$，当 $\ell=k$ 时至多 $C A^2(h_{ij}+h_{ik})$。除回 (2) 第一行即得 (7)。

## 两枚物理补腿都在根处

当 $i,j,k$ 互异，有
$$
     C_Q(3x_i-v_i-2x_j+v_j-2x_k+v_k)
                 \lesssim \Gamma_r^\tau d^4 A^3 h_{ij}h_{ik}.       \tag{8}
$$
以 $R=2x_i-v_i-x_k$ 为另一表，从差向负腿 $x_k$ 回读，只能来自 $x_i,v_j,v_k$。逐项给出上界。

* 来自 $x_i$ 时得到
  $$
       C_Q(3x_i-v_i-2x_k)\,C_Q(2x_i-v_i-2x_j+v_j-x_k+v_k).
  $$
  首项用 (5) 末行，次项将 $v_k-x_k$ 加入背景，按 (2) 末行至多 $C d^2 A^3 h_{ij}$。
* 来自 $v_k$ 时得到
  $$
       C_Q(2x_i-v_i-2x_k+v_k)\,C_Q(3x_i-v_i-2x_j+v_j-x_k).
  $$
  用 (2) 和 (7) 的第一种情形。
* 来自 $v_j$ 时得到
  $$
       C_Q(2x_i-v_i-2x_k+v_j)\,C_Q(3x_i-v_i-2x_j-x_k+v_k).
  $$
  由 (2) 与 (7)，至多为
  $C\Gamma_r^\tau d^5 A^3 h_{ik}h_{kj} h_{ij}(h_{ij}+h_{ik})$。
  这里 $h_{kj}(h_{ij}+h_{ik})\le C A h_{ik}$，故仍然足够。

三项除以 $C_Q(R)\gtrsim d A h_{ik}$ 即得 (8)。

还需要 $j=k$ 时两补腿都是同位置，真正留下的负根是三荷。这一情形为
$$
       C_Q(3x_i-v_i-3x_j+v_j)
                \lesssim \Gamma_r^\tau d^4 A^2 h_{ij}^2 .           \tag{9}
$$
空背景下，仍记 $D=D_{ij}$。分别在两端用 (6) 中的三荷反射范数，上界为 $C\Gamma_r^2 b_r^4$。另与 $2x_i-2x_j$ 交换，得
$$
 \begin{aligned}
  &C(3x_i-v_i-3x_j+v_j)\, C(2x_i-2x_j)\\
  &\qquad\le C(3x_i-3x_j)\, C(2x_i-v_i-2x_j+v_j)\\
  &\qquad\qquad+ C(3x_i-v_i-2x_j)\, C(2x_i-3x_j+v_j).
 \end{aligned}
$$
右侧第一项中 $C(3x_i-3x_j)\lesssim b_D^4/g_D$，用同一位移的背景反向核和一、二荷位置比较即可。分母 $C(2x_i-2x_j)\gtrsim b_D^2$ 仍由位置比较，将 (2)、(6) 代入，左侧第一因子至多 $C b_r^2 b_D^2$。像 (6) 后一样在两界间插值，必要时再减小 $\tau$，给出空背景的 (9)。

最后在 (3) 中取 $R=2x_i-v_i-2x_j+v_j,\ u=x_i,v=x_j$。分子两项都是 (7) 的第一种情形，其中单独的异块普通腿允许取 $p_t$ 或 $m_t$，因为那一项的 $v_\ell$ 位于双荷而非普通腿所在的块。分母用 (2) 第三行。每一步的增量至多为
$$
      \frac{C\Gamma_r^{2\tau} d^6 A^4 h_{ij}^2 h_{it}h_{jt}}
           {d^4 A^5 h_{ij}^2}
           \le C \Gamma_r^{2\tau} d^2 h_{it} h_{tj}/A .
$$
按 (1) 求和并用 (2) 乘回分母，完成 (9)。

## 为什么只要这四个比较

现在在所有活动块 $i$ 都放 $\sigma_i(x_i-v_i)$，记总表为 $Q$。还要放入的同号标签只有两种，分别为本块的 $x_i$ 和 $v_i$，权为
$$
               w(x_i)=d,\qquad w(v_i)=1/A .
$$
设 $\sigma_i=+1$，另取两枚负补腿 $u_j,u_k$。则
$$
 \boxed{\quad
       C_Q(2x_i-u_j-u_k)
           \lesssim \Gamma_r^\tau d^2 h_{ij}h_{ik} w(u_j)w(u_k).
       \quad}                                                       \tag{10}
$$
这里允许 $j=k$，但在同一个块最多只有一枚 $v_j$。事实上取出所涉及各块的背景偶极，最后每个取出块除回至少 $c A$。两个不同块若都用辅助位置，两个异号相消后只要 (5) 首行；一个辅助位置和一个物理根用 (7) 第一种情形；两枚都在物理根则是 (8)。同一个块用一枚辅助位置时用 (5) 末行，两枚都在根时用 (9)。这四种类型覆盖了所有补腿选择，(7) 的第二种情形只用于证明 (8)。

(10) 以原来的背景贯穿整条链。它与[普通补腿 (8)](background.md#同一个背景中的两条补腿)一起控制[三荷的低能算子](power.md)，不需要任何与链长一同增长的常数。
