# 移动驻定势的导数怎样经过一次真实后验

**原格推导，待复核。** C152 取 [C151](magnetic.md#结论) 的一对相邻实际报告 $q=q_t,q'=q_{t'}$ 及同一正驻定参照 $p=p_z$。$z$ 在本页为驻定磁柱坐标，$y=(q-p)\mathbf F$，$|y|\le d^{1-o(1)}$。用 [E211](../extended/model.md#结论) 的移动图 $w=w_z,\ R=R_z$，次数 $N>\rho+2$ 固定，$R(y)=y+\mathcal F_z^{[N]}(y)$。$\mathcal B$ 是在一整胞求和，$\mathcal R_q$ 为细表给粗表的真实后验，$\mathcal P_q=\mathcal R_q\mathcal B$。沿用 [C151](magnetic.md#结论) 的 $J_t$，$\mathcal J$ 为基点三次磁层至固定检测柱的响应。

## 结论

任给小的固定 $\epsilon>0$，取足够小 $\eta>0$，$n=\lceil L^2\rceil$，$L=\log(\mathrm e/d)$，逐列取
$$
       G=D w^{[N]}(y),\qquad Z=\operatorname{cut}_{d^{-\eta}}\Pi_n^p G ,
$$
$\operatorname{cut}$ 为截至相应的正负幅度。$G,Z$ 的列下标取检测柱参数的固定基。$m=C_b n$ 向上取整，$C_b$ 充分大。有
$$
 \boxed{\begin{aligned}
          J_t Z&\longrightarrow\mathcal J^{-1},\\
          J_{t'}\Pi_m^{q'}\mathcal P_q Z
                    &=J_{t'} Z\,D R(y)+O_\epsilon(d^{\rho-\epsilon}).
 \end{aligned}}                                                     \tag{1}
$$
第二行右边是在粗表上使用**同一个**字母函数 $Z$，不是对实际报告沿时间求导。

## 有限矩的低行

先给一个用于首行的一般界。报告柱 $F$ 支在 $B_r$，$r\le L^{C_0}$，$\|F\|_\infty\le d^{-C_0}$。有
$$
             |J_t F|\le C(1+r)^4\big(\|F\|_{4,q}+d^{C_0+1}\big).
                                                                    \tag{2}
$$
设 $A=\max(\|F\|_{4,q},d^{C_0+1})$。按 $|F|/A$ 分成不超过一及 $2^{k-1}<|F|/A\le2^k$，有 $k=O(L)$。第 $k$ 份的真二阶范数至多 $C 2^{-k}A$，上确界至多 $2^k A$，给真角的平均保持这两项上盖。将它送到半径 $C(1+r)2^{k/10}$ 的壁，按[单镜到整壁 (11)](../screen/crossbox.md#任意幂的传递)取幂三十，$m$ 上盖为 $C 2^{-k}A$。再用[准确行的换算](../extended/readback.md#先给报告再读回真角不改准确低行)，代价至多 $C(1+r)^4 2^{4k/10}$，对 $k$ 可和。这里只用窗口内固定倍数 $L$ 的带，精度可在给定 $C_0$ 后预留。

按 [移动图的系数](../extended/homolog.md#在势投影坐标求解)，$G$ 在任何预定有限矩有共同指数层尾。对 $1\le l\le n$ 在 $p$ 上将 $\Pi_l^p G$ 和 $\Pi_{l-1}^p G$ 分别截幅，相减后的四阶范数至多 $C e^{-cl}$。在 $q$ 上，由[比例坏集 (2)](../extended/degree.md#换律时只去掉固定比例以外)，这份四阶范数至多
$$
                  C e^{-cl}+C_\eta d^{\rho/4-2\eta}.
$$
取 $\eta<\rho/16$。由 (2) 先固定 $l_0$，$l>l_0$ 的总行上极限至多 $C e^{-c' l_0}$。固定半宽的柱按[共同实低层的连续性](../analytic/frameinverse.md#低层有共同左逆)及[响应的识别](../extended/transit.md#反向的一步和固定检测柱)，趋于 $\Pi_{l_0}^{p_0}U_{c,0}\mathcal J^{-1}$，其中 $U_{c,0}$ 是基点三次磁层的提升。确实 $G$ 的高次项系数共同有界且乘 $y$，常数项由[固定柱归一 (4)](../extended/homolog.md#归一到固定柱)给出，有限盒本身有共同逐字正底。对固定柱的 $J_t$ 极限为基点的磁三次投影行，见[用固定报告柱作初值](../extended/pole.md#磁输入只用固定报告柱作初值)。最后送 $l_0\to\infty$，由提升的右逆式得 (1) 首行。

## 先在驻定律内计算导数

以下取 $\eta$ 充分小于 $\epsilon$。凡 p 律中的势和导数均先用有限多项式，所需高矩可在 $\eta$ 之后给出。由 [E211 (2)](../extended/model.md#结论) 及实际检测柱的步长，
$$
                  |R(y)-y|\le C_\eta d^{\rho-\eta}.
$$
在[势的有限阶方程 (1)](../extended/homolog.md#在势投影坐标求解)先逐形式系数微分，再按[势更新的导数同余 (3)](../analytic/change.md)有
$$
       [\mathscr L^p(w(y))\mathcal B G]_{\le N-1}
        =G\,D R(y)+c+\sum_{\alpha=1}^3
             (\tau_{e_\alpha}-1)V_\alpha+E,
             \qquad \|E\|_{s,p}\le C_\eta d^{\rho-2\eta}.          \tag{3}
$$
$s>1$ 可取任意指定的有限值。$c$ 为常数行，原函数 $V_\alpha$ 可取任意指定的有限矩及共同指数层尾。具体地，微分左边为 $D w(R(y))D R(y)$，给 $\mathcal T$ 求导的一侧先保留 $C_p$ 居中。微分落在哪个插入，就把该处平移到原点，按三个方向拆开原函数；多出的距离权由[固定阶累积量 (2)–(3)](../extended/tempered.md#多线性乘积的预算)支付，远处无插入的空环给指数尾。$w$ 各系数同样有指数尾。将 $D w(R(y))$ 换成 $G$ 用上式，次数截断只另付 $O(d^{N-o(1)})$。这些原函数仅来自固定的形式运算，和实际势改读时可能很大的原函数分开。

## 在一次真实后验中读取

写
$$
         A=\Pi_m^{q'}\mathcal P_q Z,\qquad
         V_\alpha^*=\operatorname{cut}_{d^{-\eta}}\Pi_n^p V_\alpha .
$$
有
$$
 \left\| A-Z\,D R(y)-c-\sum_\alpha(\tau_{e_\alpha}-1)V_\alpha^*
                                     \right\|_{1,q'}
                            \le C_\eta d^{\rho-8\eta}.              \tag{4}
$$
分开核对真实后验和撤去保护的费用。

第一，在 $p$ 上，用[实际后验 (4)](../extended/feedback.md#有限对数去掉边界)于 $f=\mathcal B Z$，半宽 $n+O_b(1)$，模至多 $C_b d^{-\eta}$。得到
$$
          (\mathcal P_q Z)^\sharp
                  =[\mathscr L^p(H_t)\mathcal B Z]_{\le K}
                                      +E_1,\qquad
                    \|E_1\|_{1,p}\le C d^{\rho-3\eta}.
$$
取 $K>\max(N,\rho+2)$，$\sharp$ 按输出律 $q'$ 的半宽增量在好集上改读，$H_t$ 为[真实小势代表](../extended/entrance.md#一份同余代表)。实际先用 $s>1$ 充分近于一，使 $\rho/s>\rho-\eta$，另取足够小的 [次数误差 (1)](../extended/degree.md#次数的含义)，半宽固定幂一起吸收。按 [E211 (4)](../extended/model.md#横向回代)及其[柱归一](../extended/model.md#反向回代)，$H_t\equiv w_z^{[K]}(y)+\mathcal O_\infty$。普通平移差在后验的势槽逐阶消失。$\mathcal O_\infty$ 项同样按次数相加给 $C d^{\rho-3\eta}$ 的一阶误差。这里 $Z$ 的输入层权可先用半宽固定幂乘模界，或按本律 $p$ 的高矩截断处理。$p$ 下 $Z-G$ 在所需有限矩及层权可小于任意预定的 $d$ 幂，因层尾在 $n$ 以后指数小，截幅尾可用更高的固定矩。故最终直接以 $G$ 为输入，降到 $N-1$ 次，所舍有限阶项至少含 $N$ 份 $y$。由 (3) 得
$$
   \left\|(\mathcal P_q Z)^\sharp-
          Z\,D R(y)-c-\sum_\alpha(\tau_{e_\alpha}-1)V_\alpha^*
                  \right\|_{1,p}
                            \le C_\eta d^{\rho-4\eta}.              \tag{5}
$$

第二，取 $C_b$ 足够大。由[完整报告带](../relative/matched.md#真实报告环的分隔)，$\mathcal P_q Z$ 在半宽 $m$ 以后的 $q'$ 一阶层尾总和小于 $C d^{-\eta}e^{-c m}$。按层在好集转给 $p$，$\sharp$ 的尾同样可舍。在 $B_m$ 及所有更小半宽的输出好集交上，$\sharp$ 的前 $m$ 层准确相加为 $A$，且 $q'/p$ 在 $B_m$ 有固定上盖。其余集合的 $q'$ 质量至多 $C d^{\rho-2\eta}$，而 (4) 中所有项逐值有 $C d^{-\eta}$ 上盖。因此 (5) 推出 (4)。若 $\sharp$ 的均值单列保留，仍在好集交上准确相加。这里没有把无保护的 $p$ 高矩势作为 $q'$ 的可积测试。

最后将 (4) 限到群对称部，普通差的原函数可先投到内部不变，再在整项取空间对称。其三次行及常数行由[准确低行不计普通移位](../extended/readback.md#传递和移位)消去到任意固定幂。对误差用 [C151 (1)](magnetic.md#结论) 的第一行，取 $\eta<\epsilon/12$。这证明 (1) 末行。
