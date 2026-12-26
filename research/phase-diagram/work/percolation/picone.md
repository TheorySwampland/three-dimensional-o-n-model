# 斜场下条件符号磁化比的分部恒等式

研究推导，待复核。任意有限铁磁球面图，整数 $N\ge2$，边强 $J_{ij}>0$，场 $h_i e_X+k_i e_Y$，$h_i,k_i>0$，两坐标正交。其余分量还可有任意确定外场。先给出 $X,Y$ 以外的分量，再给定 $r_i=|X_i|$，故 $v_i=|Y_i|$ 也已定。记 $\mathbb E$ 为对这份真实记录取平均。给定记录，两轴上的符号独立。记
$$
 A_i=\langle\operatorname{sgn} X_i\rangle,\quad
 C_{ij}=\langle\operatorname{sgn} X_i\operatorname{sgn} X_j\rangle,
                \quad W_i=\langle Y_i\rangle .
$$
因此 $A_i,C_{ij}$ 用边强 $J_{ij}r_i r_j$、场 $h_i r_i$，而 $W_i$ 含实际振幅。在同一张表上只改第一套符号的边强至 $t_{ij} r_i r_j$、场至 $g_i r_i$，$t_{ij},g_i>0$。相应的单位符号均值和二点记为 $U_i,C'_{ij}$。置
$$
    R_i=U_i/A_i,\quad s_{ij}=t_{ij}/J_{ij},\qquad
                   \Phi(z)=z-1-\log z\ge0 .
$$
下面的 $\sum_{ij}$ 按有向近邻求和，每条普通边计两次。

## 有限图等式

有
$$
\begin{aligned}
 &\mathbb E\sum_i W_i A_i
    \left[g_i U_i-h_i A_i+
              \sum_{j\sim i}r_j(t_{ij} C'_{ij}-J_{ij} C_{ij})\right]\\
 &=\mathbb E\sum_{ij} W_i J_{ij}r_j A_j
       \left[\log s_{ij}+\Phi(s_{ij}R_j/R_i)\right]\\
 &\quad+\mathbb E\sum_i h_i W_i
           \left[\log(g_i/h_i)+\Phi(g_i/(h_i R_i))\right]
          -\mathbb E\sum_i k_i r_i A_i\log R_i .                   \tag{1}
\end{aligned}
$$
特别若保持场不动而降低各边，$\mathbb E\sum_{ij} W_i J_{ij}r_j A_j\log(1/s_{ij})$ 正好分为五个非负量。它们是左边两种增量的负数、右边两种 $\Phi$ 项及末项。这里 $R_i\le1$ 来自 Griffiths，未对其空间变化作预设。

给出分部。给定两轴之外的分量，剩余半径记为 $d_i$，$v_i=\sqrt{d_i^2-r_i^2}$。记 $Z_X,Z_Y$ 为两份条件符号的配分，则 $r$ 的密度正比于
$$
                 Z_X Z_Y\prod_i v_i^{-1}\,dr_i,\qquad 0<r_i<d_i .
$$
用 $W_i Z_Y/v_i$ 是带第 $i$ 处一枚单位符号的未归一积分，直接求导，
$$
    \partial_{r_i}(W_i Z_Y/v_i)
         =-\frac{r_i Z_Y}{v_i}
                     \left(k_i+\sum_{j\sim i}J_{ij}W_j\right).
$$
这是[正交磁化率取根的分部](../resample/palm.md#取根后的分部公式)在留出两个符号、两侧均有场时的版本。记
$$
    P_i=h_i A_i+\sum_{j\sim i}J_{ij} r_j C_{ij},
       \qquad
   (\mathcal L f)_i=\partial_{r_i}f_i+P_i f_i-
                                       \sum_{j\sim i} J_{ij}r_j f_j .
$$
$P_i=\partial_{r_i}\log Z_X$。对 $r_i=0$ 时消失的光滑表函数逐点分部，交换最后一项的两个端点，得
$$
             \mathbb E\sum_i W_i(\mathcal L f)_i
                       =\mathbb E\sum_i k_i r_i f_i.                \tag{2}
$$
上端 $W_i Z_Y/v_i$ 随 $v_i\to0$ 消失。特别 $\mathcal L A=h$，因为
$$
           \partial_{r_i}A_i=h_i+\sum_{j\sim i} J_{ij} r_j A_j-P_i A_i.
$$
$U$ 满足换入 $t,g,C'$ 后的相同微分式，记对应的系数为 $P'_i$。取 $f_i=A_i\log R_i$，在零端 $A_i,U_i$ 均按 $r_i$ 一次消失，商为正的光滑延拓。事实上 $A_i\ge\tanh(h_i r_i)$，$U_i$ 同理，固定有限图上逐星解析。于是
$$
 \begin{aligned}
 (\mathcal L f)_i
    &=h_i\log R_i+A_i\partial_{r_i}\log R_i
                      -\sum_j J_{ij}r_j A_j\log(R_j/R_i)\\
    &= A_i(P_i-P'_i)
      + h_i\left[\log(g_i/h_i)+\Phi(g_i/(h_iR_i))\right]\\
    &\qquad+\sum_j J_{ij} r_j A_j
                       [\log s_{ij}+\Phi(s_{ij}R_j/R_i)] .
 \end{aligned}
$$
带入 (2) 即得 (1)。

## 一阶分解

保持原场，令 $t_{ij}=J_{ij}e^{z a_{ij}}$，点表示在 $z=0$ 只对这套条件符号求导。因 $\Phi'(1)=0$，
$$
 \boxed{\begin{aligned}
  &\mathbb E\sum_{ij}W_i A_i J_{ij} r_j \dot C_{ij}
             +\mathbb E\sum_i(h_i W_i A_i+k_i r_i)\dot A_i\\
        &=\mathbb E\sum_{ij}a_{ij}W_i J_{ij} r_j
                                             (A_j-C_{ij}A_i).
 \end{aligned}}                                                     \tag{3}
$$
当 $a_{ij}\ge0$ 时左右的每一项非负。右侧用带场 Griffiths 于第 $i$ 处符号和 $ij$ 处符号积。只改一条边的 $a$，左边仍在全部点及全部边上求和。

## 三维格上的局部比较

现在取三维最近邻周期格，边长至少八，$J_{ij}=\beta$，两轴分量场均为 $h$，$0<h\le1/2$，无其它场。定义
$$
       Q=\langle X_0Y_0\rangle=\mathbb E r_0 A_0 W_0,\qquad
       M=\langle X_0\rangle=\langle Y_0\rangle .
$$
对每条有向近邻，
$$
 \boxed{\quad
    Q\asymp\mathbb E W_i A_i
       \asymp\mathbb E W_i r_j A_j
       \asymp\mathbb E W_i r_j(A_j-C_{ij}A_i).
       \quad}                                                     \tag{4}
$$
常数只依赖 $N$ 与 $\beta$ 的正紧区间。

在固定大小的窗内，把振幅换成 $r,v\ge1/4$ 的任意表，$W_i,A_i,A_j$ 各至少保留固定倍。确实只改动有界个符号键及外场，每个新参数至少为旧参数的固定倍，且新旧参数都有界。按有场符号的展开乘配分后，各项只有每边的 $\sinh$ 或 $\cosh$，给出所称比较。相应真实振幅事件给定窗外自旋有一致正概率。故前三项可在 $i+Q_3$ 内两振幅都至少 $1/4$ 时比较，这时相邻均值由 Griffiths 和单边正下界互相控制。

最后一项，只须在同一好窗证明下界。用[两份号的和差展开](noise.md#任意多枚边的差)，$A_j-C_{ij}A_i$ 是第 $i$ 处符号和 $ij$ 号积的协方差，乘配分平方后关于边强及场有非负系数。删去 $i$ 星及其场后它就是删点图上 $j$ 的均值 $A_j^*$，所以原值至少为 $c A_j^*$。反过来，把 $i$ 号积分掉，按邻点的符号单项式展开 $\cosh(h r_i+\sum_{z\sim i}\beta r_i r_z \sigma_z)$。奇数次的系数至多 $C h$，其余有界。乘上 $\sigma_j$ 后的奇数枚标签，在删点图中的均值至多为这些点的有场磁化之和，因在 FK 中必须有一个标签连到鬼点。配分比有界，故
$$
                    A_j\le C(h+\sum_{z\sim i} A_z^*).
$$
好窗上 $A_j^*\ge \tanh(h r_j)\ge c h$，各邻点都能在窗内绕过 $i$ 接到 $j$，所以 $A_z^*\le C A_j^*$。这证明 (4)。

若 $a_{ij}\ge0$，(3) 的右侧因而与 $Q\sum_{ij}a_{ij}$ 可比。特别只扰动一条指定边，仍对全部条件二点及全部条件磁化的响应总量有上下界。这里两部分的分配比例未知。

## 降温时的逆比与空间差异

保持 $g=h$，让 $t_{ij}\le\beta$，置
$$
 d_{ij}=\log(\beta/t_{ij}),\quad
       P_i^0=W_i A_i,\qquad P_{ij}=W_i r_j A_j,\qquad
       H_i=\log(A_i/U_i)\ge0 .
$$
由 (1) 直接有
$$
 \boxed{\begin{aligned}
 &\mathbb E\sum_{ij} P_i^0 r_j(\beta C_{ij}-t_{ij} C'_{ij})
       +h\,\mathbb E\sum_i P_i^0(A_i-U_i)\\
 &\quad+\beta\mathbb E\sum_{ij} P_{ij}\Phi(e^{H_i-H_j-d_{ij}})
       +h\,\mathbb E\sum_i
          [W_i\Phi(e^{H_i})+r_i A_i H_i]
       = \beta\sum_{ij}d_{ij}\langle Y_i X_j\rangle .
 \end{aligned}}                                                     \tag{5}
$$
右边与 $Q\sum d_{ij}$ 可比。若 $0\le d_{ij}\le1$，由 $e^H\le C(1+\Phi(e^H))$ 及 $\min(x^2,|x|)\le C\Phi(e^x)$，还有
$$
 \begin{aligned}
   \mathbb E\sum_{ij} P_{ij}
                  \min\big((H_i-H_j)^2,|H_i-H_j|\big)
        &\le C Q\sum_{ij} d_{ij},\\
   h\,\mathbb E\sum_i\frac{W_i A_i}{U_i}
        &\le C h M |V|+ C Q\sum_{ij}d_{ij}.
 \end{aligned}                                                      \tag{6}
$$
这里 $V$ 为顶点集。第一式用了 $d_{ij}^2\le d_{ij}$。均匀 $d$ 时，按 $W_0 A_0$ 取根并归一为 $\nu_h$，第二式给出
$$
       \nu_h\!\left[\frac h{U_0}\right]\le C(d+h M/Q).              \tag{7}
$$
$U_0/h$ 不超过冻结试验零场在本点的有权行和 $\sum_j r_j C_{0j}'(g=0)$，由 Ising 的 GHS。故 (7) 也给该行和倒数的上界。取的是有场记录乘权，尚不能换成原零场未取根律或每张表的读数。

## 任意改强时的严格余项

设 $e^{-1}\le s_{ij}\le e$，允许强弱并存。保持原场，对每条有向近邻有
$$
   \mathbb E[P_{ij}\Phi(s_{ij}R_j/R_i)
                  +P_{ji}\Phi(s_{ij}R_i/R_j)]
                                   \ge c Q \log^2 s_{ij}.
$$
确实按 (4) 的局部好窗，$\mathbb E\min(P_{ij},P_{ji})\ge cQ$，且两个 $\Phi$ 之和至少是 $2\Phi(s_{ij})$。又 $c h r_i\le U_i,A_i\le C r_i$，由保留本点场和单点更新，故 $|\log R_i|\le C+\log(1/h)$。由 (1) 得
$$
 \boxed{\begin{aligned}
   &\mathbb E\sum_{ij}P_i^0 r_j(t_{ij} C'_{ij}-\beta C_{ij})\\
   &\qquad\ge
       \beta\sum_{ij}\log s_{ij}\langle Y_i X_j\rangle
       +cQ\sum_{ij}\log^2 s_{ij}
       - C h M |V|\log(2/h).
 \end{aligned}}                                                     \tag{8}
$$
在 $\beta\in\mathcal D_N$，先固定 $h$ 取充分大的周期盒，再令 $h\downarrow0$，最后一项除以 $Q|V|$ 为 $O(h^{27/62}\log(2/h))$，圆周时可把幂改成 $4/7$。确实把两根坐标转到 $(X+Y)/\sqrt2$ 和 $(X-Y)/\sqrt2$，场强为 $\sqrt2 h$，二次谐波为 $2Q$，故可用[实际开迹长度 (1) 及发散集下界](../disorder/duration.md#在发散集上的两种正场量)。例如若在正密度的边上作均方不退化、平均对数为零的改强，(8) 在这份两轴磁化乘权下给严格的二次增量。真实记录仍使用未改动的 $\beta$，式中也未把 $W_i A_i$ 改成常表。
