# 同一份稀疏位置表上的后方分色和前方测量

**研究推导，待复核。** 用[零场双本实验](twinplain.md)的两盒和假设，特别 $N=3,4$，$\rho=1+\eta$，$0<\eta\le1/100$，W 及 $K_0=0$。本页和[下一页](twinsparse.md)将两阶段高斯报告一起换成分离的单次二值读数。不再用[逐坐标比较](twinbit.md)。本页只在预报以前需要的平方积分上比较；没有将单步的高阶跳跃直接当成连续鞅计算。

## 位置及逐点筛选

对两盒 $I_0,I$，先按后方盒再按前方盒，各盒用第一坐标递增的全序，面内次序任意。取
$$
              \tau_0=o(\tau),\qquad \tau\to0,\qquad
        m=\left\lfloor c_* (Y/\tau)^{1/3}\right\rfloor ,
$$
$c_*>0$ 是充分小的常数。以充分慢的对角列使 $m=o(R)$。每格独立掷候选币，概率在后方为 $p_0=\tau_0/Y$，在前方为 $p_1=\tau/Y$。只有自己是候选且此前最大范数距离小于 $m$ 的格点都不是候选，才列入位置表 $S_*$。因此 $S_*$ 与双样本独立，其点间距至少 $m$。在这些点读[一位](../reconnect/bit.md) $\xi_j$，给定 $U$ 与位置后条件独立，
$$
            \Pr(\xi_j=\pm1\mid U)=\tfrac12(1\pm\theta U_j),
                   \qquad 0<\theta\le 1/(2\sqrt2).
$$
历史实验逐步揭示候选币，只用 $S_*$ 上的一部分符号。称此前半径 $m$ 内无候选的点为开放点，是否开放在掷本点候选币前已知。到本点时，若列入位置表，再以 $\lambda_j/p_b$ 的概率使用符号，$b=0,1$ 表所在的盒，仅此处作下标。筛选在读取符号值以前决定。按[单次取位的条件交叉变差](twincell.md#用同一全序减速)，第 $j$ 步任意两份原读数的后验均值鞅增量的条件交叉变差是各自对 $U_j$ 的步前协方差的乘积，再乘
$$
             d_j=\frac{\theta^2\lambda_j\mathbf1_{\{j\text{ 开放}\}}}
                           {1-\theta^2\widehat U_j^2}.
                                                                    \tag{1}
$$
未用的符号不进筛选历史。候选币只为证明提供随机数，单独公布 $S_*$ 时仍能检验同一份必要下界。

## 后方

按[后方分色](twinpast.md)选 $F,G_1$ 及 $D_1/\tau_0\to0$。在后方只对 $w_j>0$ 的位置启用，取
$$
    \lambda_j=\frac{\tau_0 w_j}
            {(R w)_j+a_j^F+a_j^{G_1}+Y w_j},
        \qquad R_{ij}=\widehat{V_iV_j},\quad
                         a_i^B=\widehat{B^-V_i}.
$$
在步前取 $a_j^F,a_j^{G_1}$ 中较大的一侧判别。$F$ 侧点组成 $S$，令 $P=H_S,Q=H_{I_0\setminus S}$。不论是否开放均作判别。则[前方初值 (1)](twinpast.md#结论)全部成立。

确实按[逐点过滤](../reconnect/bit.md#逐点过滤)，$d_j\le C_\theta\lambda_j$ 仍给后方最大相关平方 $O_\theta(\tau_0)$ 及
$$
     \sum_{j\in I_0}\mathbb E d_j a_j^F a_j^{G_1}
                                \lesssim_\theta D_1+\tau_0^2.
$$
这里 $Y\sum_j w_j^2\le C_v$，只改变逆速率和的常数。在开放点 $d_j\asymp_\theta\lambda_j$，故
$$
   \sum_j w_j\mathbb E[
          \mathbf1_{\{j\text{ 开放}\}}\min(a_j^F,a_j^{G_1})]
                \lesssim_\theta \sqrt{D_1/\tau_0+\tau_0}.
$$
未开放的概率至多 $C m^3 p_0=o(1)$。其费用按**先固定全部候选币**来算，此时已采用的符号和独立筛选数仍只由先验 $U$ 及额外随机性生成，$a_j^F,a_j^{G_1}$ 对固定的候选表仍为非负鞅。故未开放点的费用至多
$$
       C m^3 p_0\sum_j w_j \mathbb E[a_j^F(0)+a_j^{G_1}(0)]=o(1).
$$
此处不在固定候选币后使用 (1)。各自判别错误的权可按鞅性从步前传到后方终点，故[线性分色 (6)](../reconnect/twin.md#一份线性量分成两色)的平方展开给 $\|P^--F^-\|_2+\|Q^--G_1^-\|_2=o(1)$。高矩和向前方的预测按[后方分色](twinpast.md)原证即可。

## 前方

在 $I$ 用[前方时钟](twinforward.md#接口和交叉费用)，每格只计算一次 $\lambda_j$，在步前计算，仍有 $\lambda_j\le p_1$。所有的 $R,a,K$ 都用同一份后方选点。以 (1) 换掉积分，
$$
       \sum_{j\in I}\mathbb E d_j a_j^P a_j^Q
                    \lesssim_\theta D_0+\tau^2,qquad
       D_0=\mathbb E[P^-Q^-]=o(1)
$$
由[接续费用 (1)](twinforward.md#接口和交叉费用)的证明，确定 $H$ 对应的交叉变差权用 $\mathbf1_{j\prec i}$。要求 $D_0/\tau\to0$ 及 $\tau_0=o(\tau)$，均可在后方实验选好以后再取。令
$$
    L_i^T=\mathbb E\sum_{j\in I:\,j_1\le i_1}d_j |K_{ij}^T|^2 ,
                    \qquad T=P,Q .
$$
同面计入该面所有点。则 $\sum_{i,T}L_i^T\gtrsim Y$，证明同[能量下界](twincap.md#上下界)，只须补充任一前方点关闭的概率至多 $C m^3 p_1\le C c_*^3<1/8$，并且在开放点 $d_j\asymp_\theta\lambda_j$。两盒间的空隙使候选币不会跨盒关闭位置，故 $D_0$ 的构造无须预知前方候选币。后方实验虽用了共同的 $m$，参数选择仍无循环。由上述平方展开直接有
$$
    D_0\lesssim\|H-F-G_1\|_2+\sqrt{D_1/\tau_0+\tau_0}
                                     +\tau_0/\tau .
$$
只须先选 $F,G_1,\tau_0$，再把 $\tau$ 取得比前两项和 $\sqrt{\tau_0}$ 都慢即可。
