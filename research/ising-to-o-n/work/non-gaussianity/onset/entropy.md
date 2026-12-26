# 极点图的相对熵支付所有低空间模式

**研究推导，待复核。** 三维零场最近邻单位球面，固定有限 $N\ge3$。在偶周期磁化率端点先取该温度的偶周期热力学极限。取 W、可积二荷纪录及[双层的首次超额水平](../largefield/level.md)的共同子列和充分大有限周期逼近。以下不用 $1-q$ 与主模宽度的比值有任何下界。主要用途是 $1-q=O(\tau)$，此时不再把主模看成接近高斯的变量。

## 量和结论

以 $\mathbb P$ 表一层原图，空间立方窗内的 $Y_i$ 用[双层压强](../largefield/pressure.md#记号和结论)的单位，单分量协方差为 $K$，$Kv=v>0$，$\|K\|_{\rm op}=\|v\|=1$。置
$$
  P=I-vv^\top,\quad M=v^\top Y,\quad U=M\cdot M',
    \qquad B=\langle P Y,P Y'\rangle ,
$$
内积合计所有位置和分量，撇号代表独立第二层。用 $d=1-\mathbb E(M^1)^4/3,\ \eta=d^{1/4},\ \tau=\eta^2$。令
$$
 \frac{d\mathbb Q}{d(\mathbb P\otimes\mathbb P)}
      =Z^{-1}e^{U+qB},\qquad
 X=\eta Y,\quad X'=\eta Y',\quad V=v^\top X,\quad V'=v^\top X'.
$$
实际只需 $0\le q\le1$ 及 $|V|^2+|V'|^2+|\tau B|$ 在 $\mathbb Q$ 下有一致小指数矩。这最后一点对首次超额图由[该文 (1)](../largefield/level.md#结论)给出。

设 $F$ 为任意确定的空间正交投影，$Fv=v$，$\tau\operatorname{rank}F=o(1)$。可取与 $F$ 无关的 $c>0$，使
$$
 \boxed{\begin{aligned}
   &(1+c-q)\,\mathbb E_{\mathbb Q}\|FPX\|^2+
       \tfrac12\mathbb E_{\mathbb Q}\left[
                |V-V'|^2+q\|FP(X-X')\|^2\right]\\
   &\hspace{25mm}\le
          q\,\mathbb E_{\mathbb Q}\langle (I-F)X,(I-F)X'\rangle+o(1).
 \end{aligned}}                                                     \tag{1}
$$
尤其取 $F$ 为向各个相对边长 $\delta$ 的格胞上 $v$ 的限制所张成空间的投影。只要
$$
     \liminf_{\delta\downarrow0}\limsup_R
          \mathbb E_{\mathbb Q}\langle (I-F)X,(I-F)X'\rangle\le0,      \tag{2}
$$
就有 $\tau\mathbb E_{\mathbb Q} B\to0$。确实 (1) 先处理互补的低模式，$\tau\mathbb E_{\mathbb Q} B$ 本身非负，由[按余模次数展开](../largefield/level.md#先取压强的一个水平)即可。各项也可用 $\mathbb P$ 定义为格距固定时的热力学极限，以下估计相同。

## 不限场形的单层估计

由[平方尾及主模谱隙](../largefield/pressure.md#初始强场的重叠)，有固定 $\gamma>0$ 使 $K\preceq I-\gamma P$，且 $(K^2)_{ii}\lesssim v_i^2$。对任意实向量场 $b$ 写
$$
          \mathcal J(b)=\|b\|^2-\tfrac{\gamma}{N}\|P b\|^2.
$$
任意固定 $L$，对 $\|b\|\le L$ 一致有
$$
      2\tau\log\mathbb E_{\mathbb P}
                       e^{\langle b,X\rangle/\tau}
                     \le\mathcal J(b)+C_L \tau^{1/16}.               \tag{3}
$$
对任何 $b$，右边也可直接用 $\|b\|^2$ 取代，因将各点实场转到同一正向只增大配分，之后用单窗次高斯和 $\|K\|=1$。

证明 (3)。仿照[有号实场的分割](../harmonic/predict.md#初图上的有号实场)，取 $D=\tau^{-1/8}$，将 $b$ 限在 $|b_i|\le Dv_i$ 得 $b_0$，其余为 $b_1$。$b_1$ 的支撑 $E$ 满足
$$
       \sum_{i\in E}v_i^2\le L^2/D^2,\qquad
       \|K_{E,E}\|_{\rm op}\le\|K_{E,E}\|_{\rm F}\lesssim L/D .
$$
故 $\mathcal J(b_0)\le\mathcal J(b)+O_L(1/D)$。对 $b_0$ 使用[保留任一分量的谱隙 (4)](../continuation/response/ising.md#保留任一分量的空间谱隙)。在那里场取 $b_0/\eta$，四阶误差乘 $\tau$ 后至多 $C\tau D^4$，这一步允许所有分量都有场。对 $b_1$ 用上面转向同一正轴的估计，保留压缩到 $E$ 的算子范数。以 $1-\epsilon,\epsilon$ 为权作 Hölder，$\epsilon=D^{-1/2}$，两份实场相应分别除以该权，得到的总误差是
$O_L(\epsilon+\tau D^4+1/(D\epsilon))$。这给 (3)。

## 在事先选定的空间上计相对熵

写 $W=|V|^2+|V'|^2+|\tau B|$。用 $F$ 的秩为 $k$，在 $F$ 像内包含全部颜色的单位球面取 $1/2$ 网，有至多 $5^{Nk}$ 个测试。由上述不保留谱隙的次高斯式，
$$
 \mathbb P\{\|FX\|^2>l\}\le 5^{Nk} e^{-l/(8\tau)}.
$$
而 $Z\ge1$，在 $W\le l/16$ 部分密度至多为 $e^{l/(16\tau)}$。因此在 $\mathbb Q$ 下 $\|FX\|^2$ 及 $\|FX'\|^2$ 都有共同小指数矩。此处用 $k\tau=o(1)$。

给 $c$ 取 $1+c=(1-\gamma/N)^{-1}$。下式不仅适用于第一层边缘 $\mathbb Q_1$ 和第二层边缘，还可用给定第二层的第一层条件律，然后对第二层平均。记 $H(\cdot\mid\cdot)$ 为相对熵，
$$
   \tau H(\mathbb Q_1\mid\mathbb P)
       \ge\tfrac12\mathbb E_{\mathbb Q}
                    [|V|^2+(1+c)\|FPX\|^2]-o(1).                    \tag{4}
$$
确实在 $\operatorname{im}F$ 上取 $\|b\|\le L$，定义
$$
       J_b(x)=\langle b,x\rangle-\mathcal J(b)/2,\qquad
       J_*(x)=\tfrac12[|v^\top x|^2+(1+c)\|FPx\|^2].
$$
在这球上取含零的 $\epsilon$ 网 $\mathcal D$，$|\mathcal D|\le 1+(1+2L/\epsilon)^{Nk}$。用 $\max_{\mathcal D}J_b/\tau$ 测试熵不等式，由 (3) 给
$$
  \tau H(\mathbb Q_1\mid\mathbb P)
   \ \ge\ \mathbb E_{\mathbb Q}\max_{b\in\mathcal D}J_b(X)
                    -\tau\log|\mathcal D|-C_L\tau^{1/16}.
$$
没有球约束时的最大点为 $vv^\top X+(1+c)FPX$。若 $\|FX\|\le L/(1+c)$，网点达到 $J_*(X)-O(\epsilon^2)$ 以上，其余部分至少达到零。依次送格距、$\epsilon\downarrow0$、$L\to\infty$，用刚证的平方尾界即得 (4)。

两份边缘相对熵的和不超过全图相对熵，而
$$
 \begin{aligned}
    \tau H(\mathbb Q\mid\mathbb P\otimes\mathbb P)
       &=\mathbb E_{\mathbb Q}[V\cdot V'+q\tau B]-\tau\log Z\\
       &\le\mathbb E_{\mathbb Q}\big[
              V\cdot V'+q\langle FPX,FPX'\rangle+
                    q\langle(I-F)X,(I-F)X'\rangle\big].
 \end{aligned}
$$
合并 (4) 和层间对称性，完成平方就是 (1)。还可在左端补上 $\tau\log Z$ 和 $\tau$ 乘两层的互信息。

### 允许从另一层选择的模式

有一项用法不需要逐格四阶或内部符号簇。允许给定第二层全部自旋后，从头选择至多 $k=o(1/\tau)$ 维的任意空间，投影记为 $F'$，要求 $F'v=v$。则
$$
  (1+c)\mathbb E_{\mathbb Q}\|F'PX\|^2
               \le 2q\tau\mathbb E_{\mathbb Q} B+o(1).              \tag{5}
$$
确实在原图上两层独立，故网的尾概率证明仍成立。对第一层先用给定第二层的熵，再按 $\mathbb Q$ 的第二层边缘平均，有限网可由可测的正交基生成。(3) 不受所选空间影响。对第二层边缘仅用一维 $v$，两熵和恰是全图熵。去掉非负项即得 (5)。若已据 (2) 消去了余迹，则连自适应非主模式的总平方也趋零。更一般地，在 (1) 右边的 $o(1)$ 外多付 $\zeta>0$，也可允许 $k\tau$ 小于只依赖 $\zeta$ 和固定常数的正数，证明中先固定 $L,\epsilon$ 再控制网费用即可。

## 回到首次超额

按[内部区间](../harmonic/interior.md)的结论，若首次超额图存在，只须考虑 $1-q=O(\tau)$。一旦得到 (2)，由 (1) 有 $\tau\mathbb E_{\mathbb Q} B\to0$，故可取 $C_R\to\infty$ 足够慢，使 $q'=q-C_R\tau\ge0$ 且
$$
        1\ge Z_R(q')/Z_R(q)
             =\mathbb E_{\mathbb Q}e^{-C_R\tau B}
             \ge\exp(-C_R\tau\mathbb E_{\mathbb Q}B)\to1 .
$$
但 $q'\to1$ 且 $(1-q')/\tau\to\infty$，故 $Z_R(q')$ 须给出精确主项，与首次超额量固定冲突。这步不要求控制 $B$ 在 $\mathbb Q$ 下的未缩放高阶矩。
