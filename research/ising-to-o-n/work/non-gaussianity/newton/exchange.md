# 从第二条内边开始保留两端的权比

**研究推导，待复核。** 取[共同窗三角](../returnpath/triangle.md)的三维零场最近邻铁磁单位球面，固定有限整数 $N\ge3$，在[偶周期磁化率端点](../../continuity/endpoint.md)先取周期热力学极限。沿用[逐边逐处界](../returnpath/pair.md)的 $G,a_R,B_R,\theta_R=B_R/a_R$。不要求 Wick 或任何纪录。$\lesssim_*$ 允许任给小正幂，全部次数固定。

## 带有不同尺度窗的指定配对

取 $j,\ell\in Q_{CS}$，$L=|j-\ell|\ge1$，$A=\sqrt{a_S}$。有 $n\ge1$ 条内边连接 $j,\ell$，另有 $c\ge2$ 条外边各自从 $j$ 或 $\ell$ 到非负窗，全部为[同表扣量的指定普通桥](../traceaxis/active.md#普通链的绝对时间)。外窗可为以下任一种，括号中是对应的系数 $w$。

* 支于 $Q_{CS}$，逐点至多 $C/(S^3 A)$ 的体积窗（$w=1$）。
* 中心为 $x\in Q_{CS}$、半径 $1\le r\le CS$ 的均匀概率窗 $Y$。记
$$
        T=r\vee\min(|x-j|,|x-\ell|),\qquad
                           w=\frac{B_S}{A B_T}.
$$

若有半径小于 $L/100$ 的概率窗，要求 $j,\ell$ 中至少有一点到这些窗的支撑都相距至少 $L/10$。所求配对质量 $P$ 满足
$$
 \boxed{\quad
  P\prod_{\rm 外窗} w
    \lesssim_* B_L^n B_S^{c-1} A^{2-c}
                 \left(\frac{\theta_L^2}{\theta_S}\right)^{n-1}.
        \quad}                                                     \tag{1}
$$
这里和下文均以最大模计距离。特别在 $L\asymp S$ 时，每多一条内边可付 $B_L\theta_L$。原[多条内边 (1)](../returnpath/triangle.md#两窗腿先不动)只付 $B_L$。关键是两枚窗腿与两端各一腿的表有一个用普通磁权给出的下界。两个真点离得很近时，要把两处附近的窗也加入同一大窗，再作交换。

## 统一外窗

令 $W_0$ 是尺度 $S$ 的[指数尾体积窗](../returnpath/triangle.md#三个零方向)，系数取得足以覆盖上述所有体积窗。再加上各概率窗 $wY$，并分别在 $j,\ell$ 加半径 $L$ 的均匀概率窗 $V_j,V_\ell$，各乘 $v=B_S/(A B_L)$。所得正窗记为 $W$。

对 $\{i,k\}=\{j,\ell\}$，有
$$
 \begin{gathered}
   A\lesssim G_i=G(i,W)\lesssim_* A,\qquad
   H_i=\langle z_i^2\bar z_W^2\rangle\lesssim_* B_S,\\
   U_{ik}=\langle z_i^2\bar z_k\bar z_W\rangle
                                      \lesssim_* A B_L .
 \end{gathered}                                                     \tag{2}
$$
确实，对一枚概率窗，记 $t=r\vee|x-i|$，按该窗取位置 $y$，距离 $d=1\vee|i-y|$。由[两尺度比较 (2)](../returnpath/pair.md#两个尺度的比较)，$a_d,B_d$ 的均值分别至多为 $C_*a_t,C_*B_t$。若中心距离大于两倍半径，用固定倍率比较；否则按二进档，利用 $d^3 a_d,d^3 B_d$ 都不减。因 $a_t\lesssim a_T,\ B_t\lesssim B_T$，有 $w a_t\lesssim_* A$，$w B_t\lesssim B_S/A$。

对两枚概率窗取 $t\le t'$，相应位置为 $y,y'$，则
$$
        \mathbb E_{y,y'}\langle z_i^2\bar z_y\bar z_{y'}\rangle
                                     \lesssim_* B_t a_{t'} .
$$
按[一访的距离界 (4)](../returnpath/pair.md#一个二荷及两个局部偶极)，$d\le d'$ 时用 $B_d a_{d'}$ 即得。反向若 $t,t'$ 可比，两平均仍足够。否则 $d'<d$ 要求第二窗半径可比 $t'$。固定 $y$，先对 $d'<d$ 合计，至多付
$C_* a_d d^3 B_d/(t')^3\lesssim_* a_{t'} B_d$，再对 $y$ 平均。乘回两窗系数即得 $H_i$ 中相应项。涉及 $W_0$ 的项由[不同尺度的混合窗 (2)](mixed.md#随距离改变小窗系数)同理成立。对 $U_{ik}$，未乘 $w$ 的一枚概率窗至多付 $C_*(a_L B_t+B_L a_t)$，乘回后用 $\theta_S\lesssim_*\theta_L$。下界只用 $W_0$。这证明 (2)。

## 分母和一条内边

如[三个零方向](../returnpath/triangle.md#三个零方向)，用两两内积为一的零方向分别标记 $j,\ell,W$，令 $M_{abc}$ 是这三类标签的乘积期望，次数依次为 $a,b,c$。记
$$
      T_n=M_{n+1,n+1,2},\qquad
      K_n^j=M_{n+2,n,2},\qquad K_n^\ell=M_{n,n+2,2}.
$$
有
$$
     T_0\gtrsim v^2 a_L^2,\qquad
                   \max(T_1,K_1^j,K_1^\ell)\lesssim_* B_L B_S .   \tag{3}
$$

在 $T_0$ 保留 $vV_j,vV_\ell$ 两腿。以 $y\in Q_{\delta L}(j),y'\in Q_{\delta L}(\ell)$ 表这两腿的真位置，$\delta\in(0,1/8)$ 固定充分小。由[空背景的四标签三角 (1)](../../large-charge/labelexchange.md#三角不等式)，
$$
 \sqrt{G(j,y)G(\ell,y')}\le
   \sqrt{\langle z_j z_\ell \bar z_y\bar z_{y'}\rangle}+
                  \sqrt{G(j,y')G(\ell,y)} .
$$
在上述两小盒内取均匀概率的二范数，左边至少 $c\delta^{-1}a_L$，末项至多 $C a_L$，用的是 $a_L\lesssim (s/L)a_s$ 于 $s=\lfloor\delta L\rfloor\ge1$。缩小 $\delta$ 固定后，得到首个下界，两小盒体积分数只损常数。对有界 $L$ 直接取 $y=j,y'=\ell$，所用正矩有固定正下界。

$K_1$ 两项用[保留一枚窗腿作背景](../returnpath/triangle.md#两窗腿先不动)及 (2)。对 $T_1$ 仍用[接回同一条桥上的两次实际访问](../returnpath/triangle.md#一条内边的两次真访问)。做有号消矩的点选在距所有小于 $L/100$ 的概率窗至少 $L/10$ 的一侧。只在半径 $L/20$ 以下留空带，因此这些小窗不动。半径至少 $L/100$ 的概率窗若要随之平移，换元后由半径扩大固定倍数的均匀窗覆盖，$T$ 只变固定倍数，故 (2) 仍可用。指数尾大窗的换元与原证明相同。这样在做完位移平均、用小盒时间上界付 $B_L$ 后，余下一访至多付 $C_* B_S$，即得 (3)。

## 冻结两枚窗腿

令 $L_n=\max(T_n,K_n^j,K_n^\ell)$，则
$$
               L_n T_0\lesssim_n L_{n-1} L_1
                                      \qquad(n\ge2).               \tag{4}
$$
在两张表上按[冻结交换 (10)](../returnpath/pair.md#同一纵轴的权和辅助偶极)，冻结 $T_0$ 的全部四枚。对 $T_n$ 选择一枚剩余 $j$ 腿，若搭档为 $\ell$ 则得到 $T_{n-1}T_1$，若为 $j$ 则得到 $K_{n-1}^\ell K_1^j$。对 $K_n^j$ 选剩余的 $\ell$ 腿，此时还有 $n-1\ge1$ 枚这样的腿。搭档为 $j$ 则得到 $K_{n-1}^j T_1$，搭档也为 $\ell$ 则第一张输出为 $M_{n+2,n-2,2}=0$，因为 $j$ 的腿数超过其余总和。对 $K_n^\ell$ 交换两处即得。这里先用三个零方向换表，再按指定配对解释输出，不能在换表前把其中一份改用不同的方向。

代入 (3) 并迭代 (4)，得到
$$
   L_n\lesssim_* B_L^n B_S
       \left(\frac{B_S}{v^2a_L^2}\right)^{n-1}
    = B_L^n B_S \left(\frac{\theta_L^2}{\theta_S}\right)^{n-1} .
$$
当 $L\ll S$ 时该因子可能大于一。适用[原来两枚窗腿的上界](../returnpath/triangle.md#两窗腿先不动)的地方可另取两者的较小者。

外窗有 $c>2$ 枚时，先将各窗乘相应的 $w$ 再放大为 $W$。若两处都有外腿，按[交换剩余窗腿](../returnpath/triangle.md#交换剩余的窗腿)，移走一枚窗腿和一枚 $j$ 或 $\ell$ 腿，内边数不变，各步至多付 $C_* B_S/A$。若只有一处有外腿，用该处钉点，保留一枚背景窗，每减少一枚额外窗同样至多付 $C_* B_S/A$。到两枚窗为止，得到 (1)。
