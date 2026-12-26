# 用另一枚热增量加权的邻片截断

**条件定理，研究推导待复核。** 在[给定中面后的邻片截断](cap.md)的三维零场自由 XY、$\beta_\chi$、W、U 下工作。保留该文的格距 $1/r$，$X=X_0$ 为整张中面，$W=X_s$ 为邻面，$0<s\le1$，$F$ 为高度 $s+[a,b]$ 内的局部磁词，$0<a<b$ 固定。$P$ 加资料下标表示条件期望。这里将截断误差配一份任意的随机权，不要求权与顶盖、邻面或磁词独立。

## 结论

设 $w$ 的各固定阶矩一致有界，且 $\|w\|_2\le C\sqrt s$。这些要求可以只在固定 $s,R$ 后的格距上极限中给出，但上界常数一致。对任意固定 $\eta>0$，$R\ge s^{-\eta}$，$R$ 充分大，有
$$
 \boxed{\quad
       \limsup_{r\to\infty}
          E\!\left[|w|\,|P_W F-P_{X,X_{s,R}} F|\right]
                             \le C_{\epsilon,\eta}s R^{-1+\epsilon}
                 \quad(\epsilon>0).
        \quad}                                                      \tag{1}
$$
还可对任意 $\epsilon>0$ 取某个 $p>1$，将该乘积的一阶范数换成 $p$ 阶范数。常数依赖固定的磁词几何和所需的有限个矩。特别可取 $w=g_s-g_0$，$g\in\mathcal V_+$，见[半群差及两面预测的格距转移](../membrane/limit.md#在大框内补齐另一套分辨率)。另外乘有限个具有各固定阶矩的变量也允许，只须在 $p$ 阶版本用 Hölder。与[无权估计 (7)](cap.md#在整面与局部片之间改进次项)相比，(1) 省下 $\sqrt s$，但半径上的指数只保留到一。应用于有限多个负幂之间的半径时，这个损失可以任意小。

## 加权的 Hellinger 不等式

用[真盖与直接项](cap.md#先补真盖再消直接项)的 $L=X\vee X_{s,R/2}$、$Y$、$\Lambda$、$n\asymp R^2$、平移磁词 $F_i$。以下误差均取格距上极限，$O(R^{-\infty})$ 表任意指定负幂。固定小 $\delta>0$，$U$ 为向量 $(F_i)_i$ 逐项截到 $[-R^\delta,R^\delta]$。置
$$
       D=P_{L,W}U-P_L U,\qquad
       B=P_{L,Y}U,\qquad
       e=P_{L,Y,W}U-B,\qquad b=P_{L,W}B-P_L B .
$$
于是 $D=b+P_{L,W} e$，且 $E|e|^2=O(R^{-\infty})$。向量模长为欧氏范数。令 $h$ 为 $Y$ 给定 $L,W$ 与给定 $L$ 的两律之间的 Hellinger 距离。由[盖的条件信息 (3)](cap.md#先补真盖再消直接项)，
$$
           E h^2\lesssim (s/R)\log^6R .
$$
特别地逐坐标有 $|b_i|\le 2R^\delta h$，所以
$$
         E(|b|^2+|D|^2)\lesssim s R^{1+2\delta}\log^6R .           \tag{2}
$$
此处只需单坐标的粗界。

以 $A_0,A_1$ 为在两律下 $B$ 的条件协方差算子范数，$A_0$ 对应给定 $L$，令 $M=\|\operatorname{Cov}(U\mid W)\|_{\rm op}$。由[两律比较 (5)](cap.md#两份条件律相互比较)及[整面向量的指数界 (5)](../mask/covariance.md#反射乘积)，
$$
 \begin{aligned}
   A_0+A_1 &\le 2M+P_L M+P_L|D|^2+2P_{L,W}|e|^2,\\
   \|M\|_k &\lesssim_k R^{1+2\delta}\qquad(1\le k<\infty).
 \end{aligned}                                                       \tag{3}
$$
第二行只在完整的 $W$ 上使用，且只需 $n^{1/2}$ 的粗算子界。若磁词的最大高度大于一，先按固定倍数放大基本格盒并将平移指标分成有界个子格，协方差正性控制交叉块。

现在任取 $w_i$，各自满足 (1) 的权条件，甚至不必来自同一平移族。令 $v_i=\min\{|w_i|,R^\delta\}\operatorname{sgn} b_i$。对每份样本冻结 $v$，在两份 $Y$ 密度的平方根差上用 Cauchy，得
$$
       0\le v\cdot b\le
          \sqrt2 h |v| (A_0+A_1+|b|^2)^{1/2}.
$$
这是对每个方向同时成立的确定不等式，故 $v$ 可以另依赖尚未给定的变量。由 $E|v|^2\lesssim ns$、$|v|^2\le n R^{2\delta}$，有
$$
 \begin{aligned}
  E[|v|^2(2M+P_LM)]&\lesssim_k n R^{1+2\delta+2\delta/k}s^{1-1/k},\\
  E[|v|^2(P_L|D|^2+|b|^2)]&\lesssim n s R^{1+4\delta}\log^6R.
 \end{aligned}
$$
第一行对 (3) 用 Hölder，第二行用 (2)。所余 $e$ 项仍任意快降。再次 Cauchy，把 $h$ 放到另一因子，得
$$
     \frac1n\sum_i E[|w_i|\,|D_i|]
              \lesssim_k s^{1-1/(2k)}
                        R^{-1+3\delta}(1+\log R)^6
                              + O(R^{-\infty}) .                    \tag{4}
$$
恢复截断及把 $b$ 换回 $D$ 只需各固定阶矩。先取 $\delta$ 小，再取 $k$ 大，用 $s^{-1}\le R^{1/\eta}$，得到所需平均界。

## 保留移动中心的权

将局部片改为以 $i$ 为中心、半径 $R$ 的方片，连同 $X$ 记为 $L_i'$。取 $w_i$ 为原权的共同切向平移，必要时可由给定真场的条件分布加独立随机数实现。因 $L\subset L_i'\subset L\vee W$，
$$
 E\!\left[|w_i|\,|P_W F_i-P_{L_i'}F_i|\right]
       \le E\!\left[(|w_i|+P_{L_i'}|w_i|)\,
                             |P_W F_i-P_LF_i|\right].
$$
右边的和仍满足全部权条件。用 (4) 对这一组权作一次估计，左边各项按平移相等，故得 (1)。最后由 Hölder 插值，先用更小的 $\epsilon$，按 $s^{-1}\le R^{1/\eta}$ 支付任意小损失，得所述 $p$ 阶版本。

例如令 $w_f=f_s-f_0$、$w_g=g_s-g_0$ 为两枚热增量，$w_f^R=P_{X,X_{s,R}} w_f$，$w_g^R$ 同理。则
$$
        \|w_f w_g-w_f^R w_g^R\|_p
                  \lesssim_{\epsilon,\eta} s R^{-1+\epsilon}.       \tag{5}
$$
用 $w_g$ 及 $w_f^R$ 分别作权即可。该式在共享的中面和邻面上成立，允许两词使用同一批格点。与 (1) 一样，此处在原格版本上取上极限，不要求先认定局部真角片投影已收敛到磁场芽投影。
