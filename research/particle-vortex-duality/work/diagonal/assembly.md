# 用真实整数外荷配分比读出整份角源响应

**研究推导，待复核。** [有序两侧带源公式](compare.md#同一带源公式)从正角概率出发，在连续 GG 上使用过局部修正角。本页将同一个极限写成原格的有限整数荷配分比之和。一步只问每枚标记胞放一枚正单位荷、一枚负单位荷、还是空表。系数有正有负。保留真实磁通窗和点荷同一位置的接触。

## 三种格点数据

沿用[比较中的三种次序](compare.md#三种次序)及 $\sigma,r,v(h)$。物理长度记 $L=\epsilon r$，XY 取 $\epsilon=1$。固定格距的两份可逐站作胞，胞宽 $d_*=\epsilon$，胞内概率为站点自身的点质量。在连续 GG，取[每胞一次的网格](packet.md#格网与乘积二范数)，$d_*=d$，胞内选点概率 $\pi_j(x)$ 正比于该页的平滑窗 $\psi(\epsilon x-d j)$。记
$$
       \mathcal I=\{j:f(d_*j/L)\ne0\},\qquad
       t_j=\frac{d_*^3\sqrt{\sigma r}}{a_1L^3}
                                    f(d_*j/L) .
$$
这里 $f$ 为任意实光滑紧支标量窗。$a_b$ 按[比较](compare.md#三种次序)定义，是下列点乘子的自发振幅，对负荷取相同的值。XY 或固定格距 GG 取 $\mathcal Z_b=1$，连续 GG 取
$$
                 \mathcal Z_b=\epsilon^{-\Delta_b}
                             \exp\{b^2G_{\rm lat}(0)/(2c)\}.
$$
约定 $a_0=\mathcal Z_0=1$。沿用[实际净流源](../match/ordered.md#联合读数)的 $[q;e^{i(v,\mathcal I_{\rm true})}]$，XY 用 Fourier 整数净流，GG 用 $X=*F/(2\pi)$，均除无荷配分。

对于胞的任一子集 $S$，各 $j\in S$ 选 $d_j=\pm1$，$x_j$ 在第 $j$ 胞，令 $q=\sum_{j\in S}d_j\delta_{x_j}$，$b=\sum_{j\in S}d_j$。写
$$
   P(q;h)=\lim_{D\to\infty}\frac1{|D|}
      \sum_{y\in D}
       \frac{\mathcal Z_{-b}}{a_b}\,
          \mathcal Z_1^{|S|}
           [\,q-b\delta_y\,;\exp(i(v(h),\mathcal I_{\rm true}))\,] .  \tag{1}
$$
$D$ 表远盒，离当前支撑的距离和盒边长均趋无穷。若 $b=0$ 就省略该平均。这一步在每个格距、每个给定物理长度先做，热力学极限在它之前。连续 GG 所需全部 $a_b$ 的正下极限由[正平台传递](inherit.md#参数和结论)逐个给出；此处没有要求它们随 $|S|$ 一致有界。

## 结论

构造只读原配分的多项式
$$
  \mathcal F_L(f,h)=
     \sum_{S\subseteq\mathcal I}
         \sum_{\mathbf d\in\{\pm1\}^S}
           \Big(\prod_{j\in S}d_jt_j/2\Big)
                 \int P(q;h)\prod_{j\in S}d\pi_j(x_j).
$$
则三种次序分别给
$$
 \boxed{\quad
       \mathcal F_L(f,h)\ \longrightarrow\
      \exp\{-\alpha(f,G f)/2-i(\nabla G f,h)-\|P_T h\|_2^2/2\}.
       \quad}                                                       \tag{2}
$$
$\alpha$ 依次为 $1,c_e^2w\lambda_{\epsilon,t},c_e^2w_t\lambda_t$。可取任意固定阶磁通源导数，可再带一次实标量源导数。特别只取一次标量导数时全部三份相同。连续次序可用先格距后长度的上、下极限，若每个 $L$ 又取了共同聚点则所有选择有同一极限。$f$ 项的总荷由真实的远反荷平衡，(2) 没有在非中性扇区直接赋一个非零配分。

## 消去局部修正

先用[反荷送远](outward.md#任意方向的极限)或 XY 的不变相位平均，把 (1) 写成
$$
            E\left[\mathscr D_r(h)
                  \prod_{j\in S}\mathcal Z_{d_j}
                                 Z_{x_j}^{d_j}\bar U_{d_j}\right].
$$
远盒不变角乘积按荷相加，由[定层相位投影](../match/ordered.md#分离角角色)给出。对复参数，固定层的指数矩允许极限传递。于是 $\mathcal F_L$ 等于将每个裸角标记按所在胞求平均，取一加该平均虚部乘 $i t_j$，再把所有胞相乘后与 $\mathscr D_r(h)$ 配对。

在连续 GG，选择 $\delta<d_*/20$ 的[局部修正](coat.md#定义)，令
$$
         \eta_x=(D p_x,v(h)),\qquad
         V_j^\pm(h)=\sum_x\pi_j(x)\,
                        e^{\mp i\eta_x} C_{\pm1}^\delta(x)\bar U_{\pm1},
                   \quad
         B_j(h)=\frac{V_j^+(h)-V_j^-(h)}{2i}.
$$
有逐层精确恒等式
$$
         \mathcal F_L(f,h)=
              E\left[\mathscr D_r(h)\prod_j(1+i t_j B_j(h))\right]. \tag{3}
$$
确实每项的修正球分离，按[梯度配方 (3)](coat.md#矩恒等式)，另乘 $\mathscr D_r(h)$ 后，每个修正角相对裸定标角多出 $e^{i d_j\eta_{x_j}}$。具体是把 $v$ 换成 $v+i\sum_j d_jD p_{x_j}/c$ 时，完全平方留下这个交叉项。故 (3) 的显式相位恰好抵消。这里的 $V_j^-(h)$ 在复 $h$ 时按公式延拓，不取 $V_j^+(h)$ 的共轭。另两种情形以普通角的虚部作 $B_j$，不含额外相位。

## 指数逼近及导数

对固定组复流窗参数紧集，有
$$
                        \max_x|\eta_x|\le C_{\delta,h}L^{-5/2}.
$$
在 $\eta_x$ 中作分部求和，$D^*v$ 上界为 $C_h/(\sqrt\sigma r^{5/2})$，而 $\sum|p_x|\le C_\delta \epsilon^{-2}$，代入 $\sigma=c_e^2\epsilon w_t$ 即得。写 $B_j(h)=B_j(0)+L^{-5/2}F_j(h)$。每个 $F_j$ 是两种修正角的胞内积分，确定性权相对 $\pi_j$ 一致有界。因此[每胞两枚荷的棋盘界 (1)](packet.md#格网与乘积二范数)给
$$
     E\prod_{j\in I}
            (|B_j(0)|^2+|F_j(h)|^2)\le C^{|I|}.
$$
确实可先以两种符号胞积分的模方之和控制每个因子，再在每种模方中用相对权上界。胞内总荷为零且每胞两枚，符号选择只使常数乘固定倍数。另有每一胞的一致四阶矩，由[碰撞界](smear.md#碰撞界)的固定四槽估计给出。

现在 $\sum_j |t_j|=O(\sqrt L)$，$\sum_j t_j^2=O(L^{-2})$。对任意胞子集 $J$，有
$$
    \left\|\prod_{j\in J}(1+i t_j B_j(h))
               -\exp(i\sum_{j\in J} t_j B_j(0))\right\|_2
                                      =O(L^{-1}).                   \tag{4}
$$
$h=0$ 已由[正弦块逼近 (3)](packet.md#用乘积代替正弦)证明。对复 $h$，各因子的模方至多
$$
      1+C(t_j^2+|t_j|L^{-5/2})
                     (1+|B_j(0)|^2+|F_j(h)|^2).
$$
故任一中间乘积还可另乘一个未用胞的 $F_j(h)$，其二范数统一有界。逐个改变因子，二范数总差至多 $C L^{-5/2}\sum |t_j|$，得 (4)。

(4) 与 $\mathscr D_r(h)$ 的二阶矩界使 (3) 可以在期望中换成指数。对一次角导数方向 $g$，逐项求导，只需将乘积中除本胞的所有因子换成同一指数。每项的未乘权误差按 (4)、所属胞的一致四阶矩和 $\mathscr D_r(h)$ 的四阶矩上界至多 $O(L^{-1}+|t_j|)$。另换掉 $B_j(h)-B_j(0)$ 只付 $O(L^{-5/2})$。再乘 $|t_j(g)|$ 求和，总误差趋零。

由[固定间距抽样 (2)](packet.md#固定间距抽样)线性和 $\sum t_j B_j(0)$ 在二范数中等价于[同一带源公式](compare.md#同一带源公式)的 $\Psi_{1,r}(f)$。该抽样证明只读二点，对任意 $f$ 有效，不要求其径向或积分一。另两种次序的线性和已是原角窗。故由联合弱收敛和普通二阶矩界，乘一个流源指数以及一次额外角窗后仍可传递。对流源的复紧集一致有界，以全纯极限取任意固定阶流导数即得 (2)。

还可只使用单位荷及其相反荷。将 (1) 的单枚 $-b$ 改为 $|b|$ 枚同号单位荷，各自独立在远盒平均，共同除以 $a_1^{|b|}$ 并各乘 $\mathcal Z_1$。这是模一不变角乘积的原定义，固定层先取远平均使它等于前式。故 (2) 为只需单位磁通 $2\pi$ 的读数。
