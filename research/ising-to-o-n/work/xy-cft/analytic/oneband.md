# 一座细盒里的二阶局部项只在左端付启动费

**条件推导，待复核。** 取[一次细盒输入](oneside.md)，且对每个固定 $C'$，在所用各层有
$$
          \|(p-q_j)_{B_{\lceil L^{C'}\rceil}}\|_{\rm TV}
                                          \le d^{1-o(1)} .          \tag{1}
$$

$k=\lfloor\eta L/(12\log b)\rfloor$。以下只用从 $i$ 至 $i+4k$ 的真实 $q$，在取 (1) 时也只用这一段。$V_j=\mathcal P_{j:i} T$ 用[有限盒截幅](oneside.md#在以后若干层使用同一份细输入)后的中心化 $T$。截幅幂固定充分大。

## 经过短启动段

取[实际列与行](signal.md)的 $L_{j,l},M_{j,l},O_{j,l}$。存在 $c,\sigma_1>0$ 及同一批系数 $a_j$ 使对 $i+k\le j<i+4k$，

$$
 \boxed{\begin{aligned}
  |a_j|+\|V_j\|_{1+\sigma_1,m;q_j}&\le d^{1-o(1)},\\
  a_j &=\sum_{n=i}^{j-1}M_{n,j-n}a_n+r_j,\qquad
  V_j =\sum_{n=i}^{j-1}L_{n,j-n}a_n+W_j,\\
  |r_j|+\|W_j\|_{1+\sigma_1,m;q_j}&\le d^{1+c} .
 \end{aligned}}                                                     \tag{2}
$$

$m$ 可取任一固定层权。对 $i\le n<i+k$ 也有 $|a_n|\le d^{1-o(1)}$。$\sigma_1,c$ 可先于 $m$ 选定。所有误差与有限个起点一致。

在[微观位移分解](phase.md)中只将 $h$ 换成 $\lceil\epsilon L\rceil$，$\epsilon>0$ 可任意小。对原格上的 $E[|T|\mid\text{真角}]$ 及其每一份微观平移，用[单镜到整壁 (11)](../screen/crossbox.md#任意幂的传递)。各单镜由真实 Cauchy 不等式至多 $\|T\|_{2,q_i}$。支撑至多 $C S_i L^C$，终端半宽为 $c S_i b^h$，起点模至多 $C d^{-C_1}$。固定 $\epsilon$ 后可把 (11) 的幂取到足以使起点残量小于 $d^4$。所以[第一份分解 (2)–(3)](phase.md#第一份分解)中原有的 $m_*$ 在此可换为 $C_\epsilon d^{1-o(1)}$。对私人零和项先取绝对值，仍由这一非负输入在小壁上的同一上盖控制。

仿照[去掉每次新生低项 (5)–(8)](phase.md#去掉每层新产生的低项)，以 $l=j-i$ 得到系数 $r_j$ 与余项 $W_j$，在 $l<h$ 前只完整传递。合并[单输入的下三角恒等式 (2)–(3)](source.md#给定一列来源)，准确给出 (2) 第二行。还有某个 $\alpha>0$ 不依赖 $\epsilon$ 使

$$
  |r_j|+\|W_j\|_{1,q_j}
              \le C_\epsilon d^{1-o(1)}
                    \exp\{(3\log b+\alpha)h-\alpha l\}.             \tag{3}
$$

对 $l<h$ 由塔式直接有 $b^{3l}\|T\|_1$。以后就用真壁的收缩和位移差的二阶衰减。整个区间在 $L^\infty$ 有 $d^{-C_3}$ 费用，在 $n\ge C L^{C_3}$ 后有 $C d^{-C_3}e^{-c' n}$ 的一阶空间尾。由[真实终端环](../relative/reverse.md#固定输入的空间层尾)和[一枚壁核的预测 (2)](carrier.md#两种位移集合)即可，$C_3$ 可独立于 $\epsilon$。故在 $l\ge k/2$ 取 $\epsilon$ 充分小，再取 $\sigma_1>0$ 充分小，插值得到 (2) 末行，尚有严格余量。

## 左端附近的观测

对整窗的全部 $j<i+4k$，由[一次细盒配对 (3)](oneside.md#在以后若干层使用同一份细输入)及本页 (1)，每个固定观测柱 $F_\beta$ 满足
$$
                 |\mathcal B_j(F_\beta,V_j)|\le d^{1-o(1)} .
$$
配 $W_j$ 时，只用其一阶和乘同一层的模一观测。在平移距离小于 $L^{C_4}$ 处逐项按 (3) 支付，$C_4>C_3+2$。其外先取 $W_j$ 的半径为平移距离小比例的投影，空间尾及模上盖配合真实完整粗环给可和的指数小量。因而
$$
 \left|\sum_{n=i}^{j-1}O_{n,j-n}a_n\right|+|r_j|
       \le C_\epsilon d^{1-o(1)}
                        \left(1+e^{C_5\epsilon L-\alpha(j-i)}\right).
                                                                    \tag{4}
$$
按[一侧的左逆 (4)](signal.md#观测的行矩阵)及[移动系数吸收](couple.md#由实际柱控制系数)，右端的 $\alpha$ 可略减至小于所有左逆系数的共同指数率，$a_j$ 满足 (4) 的同一上盖。只需因果卷积，末层不用未来一步。

剩下的 $d^{-C_5\epsilon}$ 由选 $\epsilon\downarrow0$ 足够慢吸收为 $d^{-o(1)}$。具体地取一列 $\epsilon_m\downarrow0$，逐次把 $d$ 的上限缩小，使 $C_{\epsilon_m}\le d^{-\epsilon_m}$、$b^{\epsilon_m L}\gg L^{C_3}$，并确保所需真壁及 (11) 的所有误差成立。上节所取 $c,\sigma_1$ 可对这列共用。这样做只是在同一个 $V_j$ 上重新选分解，没有改动原来的 $T$ 或 (1)。至此 $|a_n|\le d^{1-o(1)}$ 在整窗成立，按[实际列的指数和 (2)](signal.md#实际上界和固定长度的极限)，$l\ge k$ 处的 $V_j$ 得到 (2) 第一行。
