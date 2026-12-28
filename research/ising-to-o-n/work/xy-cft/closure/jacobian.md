# 真实磁块与驻定漂移的导数

**原格推导，待复核。** C153 取 [C151](magnetic.md#结论) 的低速窗口。设磁三次层非空。$x=x_t^\sharp$ 是 [Ca7](../calibration/common.md#固定坐标) 的实际点矩坐标，$\widetilde F$ 为同页沿实零层的 Whitney 延拓，次数 $N>\rho+2$ 且满足该页的有限阶要求。用 $f$ 表[解析替代](../transport/force.md#解析替代与相对配对)，$G(x)$ 表相应的解析正定配对。$D_{\rm m}=P_{\rm m}D_*(t)|_{S_{\rm m}}$ 是原正交坐标中真实对称矩阵的磁压缩。$\ell=\log b$。

## 两种导数精度

任给小的固定 $\epsilon>0$，有实可逆矩阵 $L_t\to\mathcal J^{-1}$，使
$$
 \boxed{\quad
       D_{\rm m} L_t
             =-\frac1\ell L_t\log(1+D\widetilde F(x))
                          +O_\epsilon(d^{\rho-\epsilon}).
         \quad}                                                      \tag{1}
$$
这里取单位阵附近的矩阵对数。$\mathcal J$ 是磁三次层到固定检测柱的响应。$L_t$ 可依赖所取精度和窗口，(1) 不比较 $L_t$ 在不同时刻的导数。

令 $O=G(0)^{1/2}\mathcal J$，它是正交矩阵，由[零次配对](../taylor/metric.md#全部有限弧上的同一配对)。以基点物理坐标定义解析对称矩阵
$$
        D_f(x)=-\frac1\ell O^\mathsf T
            \operatorname{sym}\!\big(G(x)^{1/2}Df(x)G(x)^{-1/2}\big) O .
$$
置 $U_t=L_tG(x)^{-1/2}O\to1$。以 $a=d^{\gamma+o(1)}$ 为本处或可比的共同活动，另有
$$
 \boxed{\quad
       |(D_{\rm m}U_t-U_t D_f(x))u|
                      \le o(1)\big(a |u|+|D_f(x)u|\big).
        \quad}                                                       \tag{2}
$$
特别当 $D_f(x)u=O(a)$ 且 $u$ 有界，右侧为 $o(a)$，没有把 $D_f$ 其余本征值的大小带入。未在全空间以绝对 $o(a)$ 替换两矩阵。

## 真实一次报告传递

取 [C152 (1)](tangent.md#结论) 的截幅柱 $Z$，令
$$
                  L_t=J_t Z,\qquad y=(q_t-p_z)\mathbf F .
$$
$L_t$ 和逆共同有界，趋于所需值。按[真实整胞更新对准确行的作用 (2)](../extended/readback.md#传递和移位)，
$$
 \begin{aligned}
       J_{t'}\Pi_m^{q'}\mathcal P_q Z
        &= P_{\rm m}T_3(t,\ell)\lambda_{3,t}\mathcal U_t Z
                                                  +O(d^{\rho+1})\\
        &= T_{3,{\rm mm}}(t,\ell) L_t
                                                  +O(d^{\rho-\epsilon}).
 \end{aligned}
$$
这里及以下各处可先将目标损失取为 $\epsilon$ 的小固定分数。第二行非磁输入由 [Ac15](../activation/row.md#结论) 有 $d^{\gamma-\epsilon/4}$ 上盖，含 C152 的小截幅幂及从半宽 $\lceil L^2\rceil$ 壁换回所付的对数幂。交叉换算块由 [Ac14 (4)](../activation/block.md#对真实列和换算的结论) 另付一份近半阶。

按[矩阵的对称读法](../extended/codazzi.md#结论)，在一步内 $D_*(t)-M_3(t)=O(d^{\rho-o(1)})$，$D_*$ 的变化同阶。固定步换算故为 $e^{-\ell D_*(t)}+O(d^{\rho-o(1)})$。$D_*$ 的交叉块本身为 $O(d^{\gamma-\epsilon/4})$，由 Ac14 的末段对数比较。指数中从磁到磁的各项，若曾离开磁块，至少含两份交叉块。因此
$$
              T_{3,{\rm mm}}(t,\ell)=e^{-\ell D_{\rm m}}
                                                +O(d^{\rho-\epsilon}).
$$
另一侧用 C152 (1) 末行及 [C151 (1)](magnetic.md#结论) 对同一 $Z$ 的移位估计，得到
$$
                  e^{-\ell D_{\rm m}}L_t
                           =L_t D R_z^{[N]}(y)+O(d^{\rho-\epsilon}).
$$
按 [E215 的 Whitney 结论](../extended/whitney.md#结论)，$\widetilde F$ 在 $z$ 的 Taylor 系数为 $\mathcal F_z$ 的相应系数，故可将导数改成 $1+D\widetilde F(z+y)$，余量为 $O(|y|^N)$。由 Ca7 的 $|x-z-y|\le C_\epsilon d^{\rho-\epsilon}$ 及二阶有界，还可把自变量换到 $x$。两矩阵趋于一，对数幂级数或固定圆积分保持误差，即得 (1)。

## 只对一条方向作差分

[C140 (1)](static.md#完整矩阵作用在真实列上) 给出 $|f(x)|=O(a^2)$。由[逐次主化相除](../sixshell/divide.md#已有延拓时只需最高总次数)，$E=\widetilde F-f$ 满足 $|E(y)|=o(1)|f(y)|$ 当 $y\to0$。两边均至少二阶连续，在零点 $f(0)=0,\ Df(0)=0$，故 $D^2 E(0)=0$。于是对每个单位向量 $q$，
$$
   \begin{aligned}
     |DE(x)q|
       &\le a^{-1}\big(|E(x+aq)|+|E(x)|\big)+o(a)\\
       &\le o(1)\big(a+|Df(x)q|\big).
   \end{aligned}                                                     \tag{3}
$$
所有小量在单位球上一致。第一行用 $D^2 E$ 在这份小球上的上盖趋零，第二行用 $f$ 的普通 Taylor。若漂移恒零，(3) 亦直接成立。未对 $o(|f|)$ 记号作形式微分。

因 $\log(1+D\widetilde F)-D\widetilde F$ 作用于 $q$ 时至多为 $C\|D\widetilde F\||D\widetilde F q|$，同一替代适用于对数。由解析配对的 $|\operatorname{skew}(G D f)|\le C |f|=O(a^2)$，$G^{1/2} Df G^{-1/2}$ 取对称部只损 $O(a^2)$。代 $q=G(x)^{-1/2}O u$，用 (3) 的齐次形式及 $d^{\rho-\epsilon}=o(a)$，得到 (2)。
