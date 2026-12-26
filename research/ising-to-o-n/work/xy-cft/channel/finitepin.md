# 真温度下有限段的小接线

**条件定理，研究推导待复核。** 三维零场自由 XY，取 $\beta_*=\beta_\chi$。假设[标准柱的相位曲率](../../os/vector/twist.md) $\sup_r\mathcal T_r(\beta_*)<\infty$。令 $Y_r$ 为临界二荷二点在 $Q_r$ 的和。给 $0<\tau\ll1$，置
$$
                  n=\min\{r\ge 1:\ \tau^2 r^3Y_r\ge1\}.
$$
记 $\gamma\in(1/2,3/4)$ 为[真角预测](character.md)与[整盒稳定](coherence.md)中可共用的指数。固定 $1/2<\alpha<\gamma$、$K<\infty$。

设 $|\beta-\beta_*|\le\tau$ 且 $1\le N\le c_K n$，
$$
                   \max_{r\le N}\mathcal T_r(\beta)\le K .         \tag{1}
$$
则在该温度及任意删弱边图中
$$
  \boxed{\qquad
             T(Q_s,\partial Q_R)\le C_K (s/R)^\alpha,
                         \qquad 1\le s\le R/8,\quad R\le N .
         \qquad}                                                    \tag{2}
$$
$T$ 为两端全钉的相对角曲率。常数还可依赖选定的指数和临界模型。任意在 $Q_s$ 内的一端及另一端在 $Q_R$ 外时也有此界。允许按固定倍数扩大 $R$ 的上限，放大倍数计入常数。这里将 (1) 推到 (2) 只用固定比例的一次真角变差比较。

## 钉扎密度转移

写 $\mu_\beta$ 为真温度的全格自由极限。先在此态取 $A=Q_s$ 与 $B=\partial Q_{Ls}$，$L$ 为充分大的偶整数，$Ls\le N$。令
$$
   U=\partial Q_{5s},\qquad
   V=\partial Q_{Ls/2}\cup\partial Q_{2Ls}.
$$
相对于各点概率 Haar 取密度，定义
$$
       H_A=\frac{p_{\beta,A\mid U}(0)}{p_{\beta,A}(0)},\qquad
       H_B=\frac{p_{\beta,B\mid V}(0)}{p_{\beta,B}(0)} .
$$
零表示该组全部固定为零角。两个条件核由有限图 Gibbs 公式给出。因两处的内域互离，
$$
      E_\beta H_A=E_\beta H_B=1,\qquad
      E_\beta H_A H_B
           =\frac{p_{\beta,A,B}(0,0)}
                   {p_{\beta,A}(0)p_{\beta,B}(0)}
           \ge\sqrt{1+2T_\beta(A,B)} .
$$
末步由[相对角混合压强的下界 (4)](../../lee/phase/angle.md#反向控制与等价判据)取钉扎极限。把 $A$ 或 $B$ 分成固定个数的小片，[两端分片 (2)](../../lee/series.md#串联与分片)及[标准柱上盖 (3)](../../os/vector/twist.md#把三维环带压到一个标准柱体)给
$$
                       T_\beta(A,U)+T_\beta(B,V)\le C(K+1).
$$
所取半径均不超过 $N$。小半径用端点相接的总键强。由[局部钉扎密度 (2)](../smoothing/pin.md#局部钉扎密度)，有 $0\le H_A,H_B\le C_K$，与 $L$ 无关。

将**同一对函数**放回原临界自由态。由[任意单端读数 (2)](character.md)及其有界性，
$$
                    |\operatorname{Cov}_{\beta_*}(H_A,H_B)|
                               \le C_K L^{-\gamma}.
$$
而整张 $Q_{2Ls}$ 真角在两态间的变差至多 $C(N/n)^{2\gamma}$，由[真温度的整盒稳定 (1)](coherence.md#完整角表)，两态均半周不变。因此
$$
               T_\beta(Q_s,\partial Q_{Ls})
                   \le C_K\big(L^{-\gamma}+(N/n)^{2\gamma}\big).
$$
这里由前述固定比例界可吸收开方的常数。先固定 $L$ 大，再取 $c_K$ 小，使右侧不超过 $\tfrac12 L^{-\alpha}$。

## 串联

按[接线串联 (1)](../../lee/series.md#串联与分片)，每道 $s,Ls,L^2s,\ldots$ 的相邻整壳至多付 $L^{-\alpha}$ 的接线点积。首端用整盒，每道内壳也可扩大到整盒。于是端点积至多 $L^\alpha(s/R)^\alpha$。由[曲率与点积比较](../../lee/phase/angle.md#反向控制与等价判据)在点积小于 $1/2$ 时得到 (2)，其余比值用固定比例界。另一端在 $Q_R$ 外时可将该端扩大到含 $\partial Q_R$ 的全部外部，内侧曲率只由该壳确定。扩大上限到固定倍数的 $N$ 时，在 $N$ 处止住串联，固定比例界仍可把内端分成固定若干片以只用 $\le N$ 的标准柱。最后按[相位 Rayleigh 比较](../../lee/phase/rayleigh.md)传到所有删弱图。
