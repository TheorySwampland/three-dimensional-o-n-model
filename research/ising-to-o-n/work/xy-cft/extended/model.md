# 移动正驻定端的高阶真实步与全部较低矩

**研究推导，待复核。** 沿[实际链减正驻定律](pivot.md)，允许完整物理空间有任意额外荷。$p=p_t$ 在每个窗口内固定，$q_{j+1}=K_*q_j$。使用[两端的熵势](../joining/order.md)及[固定检测的有限阶图](homolog.md#归一到固定柱)。不要求 $p$ 距最初聚点的大小受下列 $d$ 的幂控制。

## 结论

固定 $1<\rho<\infty$，$a\ge4$，$L=\log(e/d)$。对任意 $C_f>0$、整数 $N\ge1$、$\epsilon,\eta>0$，可选充分小实参数球、$C_*>C_f$ 充分大及 $\lambda_*>0$ 充分小，使
$$
       d_{\rho,a}(q_j,p)\le d e^{\lambda |j|}\quad
               (|j|\le C_*L,\quad 0\le\lambda\le\lambda_*)
                                                                    \tag{1}
$$
蕴含以下结果。记 $y_j=(q_j-p)\mathbf F$。对所有 $|j|\le C_f L$ 和任意 $B_n$ 上的柱 $f$，
$$
 \boxed{\begin{aligned}
    |y_{j+1}-y_j-[\mathcal F_t]_{\le N}(y_j)|
                    &\le C (|y_j|^{N+1}+d^{\rho-\epsilon}),\\
   |q_j f-[\mathcal Q_t]_{\le N}(y_j) f|
                    &\le C(1+n)^C (|y_j|^{N+1}+d^{\rho-\epsilon})
                                                            \|f\|_\infty,\\
              |y_j|&\le C e^{\eta |j|}|y_0|+C d^{\rho-\epsilon}.
 \end{aligned}}                                                      \tag{2}
$$
特别 $y_0=0$ 时，漂移及所有固定柱误差都达到 $d^{\rho-\epsilon}$。固定 $1\le s<\rho$ 及 $1<\tau<\rho/s$，还可同时得到
$$
  \boxed{\qquad
     \|g_{j,n}\|_{s,(p+q_j)/2}
          \le C(1+n)^3\big(e^{\eta |j|}|y_0|+d^\tau\big),
                    \qquad n\ge1 .
       \qquad}                                                      \tag{3}
$$
$g_{j,n}=(q_{j,B_n}-p_{B_n})/(q_{j,B_n}+p_{B_n})$。这把[第一次插值 (1)](fraction.md#结论)中的上限对任意 $\rho>2$ 也提高到 $\rho/s$。保留严格降矩，未得 $s=\rho$ 处的超一次幂。

## 横向回代

取 $K\ge\max(N,\rho)$ 的整数，将[未换坐标的方程 (1)](homolog.md#在势投影坐标求解)解至 $K$ 次，以下 $W,T,Q$ 表这些截断多项式。用[次数运算](degree.md)，令 $H_j,z_j=J_c H_j$ 取自[真实小势 (3)](entrance.md#一份同余代表)。将证明
$$
 \begin{aligned}
        H_j&\equiv W(z_j)+\mathcal O_\infty,\\
        z_{j+1}&=T(z_j)+\mathcal O_\infty^0,\\
        \widehat q_j&=Q(z_j)+\mathcal O_\infty^*.
 \end{aligned}                                                       \tag{4}
$$
设 $H_j-W(z_j)\equiv Y_j=\mathcal O_k$，可令 $pY_j=0$，且 $J_cY_j=0$，初值 $k=1$。按[真实更新 (1)](feedback.md)与形式平移差相容性，有
$$
     H_{j+1}\equiv W(T(z_j))+\mathcal P Y_j+\mathcal O_{k+1}
                     \qquad(1\le k\le K).
$$
确实非线性差至少有一枚 $Y_j$ 和另一枚一次以上的槽，有限多项式中 $K$ 次以后的项已有 $K+1$ 次费用。取 $J_c$ 后得 $z_{j+1}=T(z_j)+\mathcal O_{k+1}^0$。故原来选择的一份 $Y_j$ 满足准确等式
$$
         Y_{j+1}=\mathcal P Y_j+R_j+D_j,\qquad
             R_j=\mathcal O_{k+1},\quad D_j\equiv0 .
$$
可取两份均居中，$JD_j=0$。非真空且低于三次簇的坐标由未来 $l=\lceil C_0L\rceil$ 步逆传得到 $\mathcal O_{k+1}^0$，高带由过去 $l$ 步传递。各 $\mathcal P^i D_{j-i-1}$ 保持为平移差，整份扣除即可。余下的高带是
$$
      \mathcal P^l Q_>Y_{j-l}
              +\sum_{i=0}^{l-1}\mathcal P^i Q_>R_{j-1-i},
                    \qquad Q_>=1-UJ.
$$
[谱尾 (1)](tempered.md#两个方向的谱尾)给 $\mathcal O_{k+1}$，因为只须在每份输入上略升矩，$C_0$ 取充分大即可。连同低带给新的代表。各步所删的原函数均可保留至下一轮所需的有限矩和层权，传任意 $i\le l$ 步时沿[整块重排](../trial/flux.md#势的分解)只作一次终端预测，没有对 $D_j$ 自身求小界。每轮两侧各多留 $l$ 步，有限轮后得 (4) 前两行。

## 反向回代

置 $D'_j=\widehat q_j-Q(z_j)$，$D'_j(1)=0$。由[实际读取 (3)](degree.md#对偶的读取)它为 $\mathcal O_1^*$。由 (4) 前两行和[两向更新](feedback.md)，
$$
      D'_j=D'_{j+1}\mathcal L
        +D'_{j+1}\left([\mathscr L(W(\cdot))]_{\le K}(z_j)-\mathcal L\right)
        +\mathcal O_\infty^* .
$$
取测试时右边第二项有一枚以上的 $z_j$。因此若 $D'_{j+1}=\mathcal O_k^*$，该项为 $\mathcal O_{k+1}^*$。把第一项向未来迭代 $l$ 步，对 $X-pX$ 使用[反向谱尾](tempered.md#两个方向的谱尾)，测试的输入矩可任意略高于算子输出矩。末项可压至 $\mathcal O_\infty^*$，各源项加和仍为 $\mathcal O_{k+1}^*$。有限轮给 (4) 末行。

对 $B_n$ 上模一测试，(4) 最后一项可取 $u$ 充分大使实际误差至多 $C(1+n)^C d^{\rho-\epsilon}$，用[读取 (3)](degree.md#对偶的读取)即可回到 $q_j$。固定检测给 $y_j=\Phi(z_j)+\mathcal O_\infty^0$，故 $z_j=[\Phi^{-1}]_{\le K}(y_j)+\mathcal O_\infty^0$。代入得到 (2) 前两行至 $K$ 次，降至 $N$ 次用系数共同上盖。取 $R_t=\mathrm{id}+[\mathcal F_t]_{\le K}$。$D R_t(0)=J_t^x B_t(J_t^x)^{-1}$ 一致趋近一，故可使 $\|D R_t-1\|$ 在所有 $y_j$ 至零的线段上一致充分小。前向及反向估计 $|y_{j\pm1}|\le e^\delta|y_j|+C d^{\rho-\epsilon/3}$，取 $\delta<\eta$ 且 $\delta C_f<\epsilon/3$，得 (2) 末行。

## 保持半宽权

先取 $s>1$，$s=1$ 可由稍大的阶得出。以 $s<\rho$ 固定，选更小的指数损失使 $\tau<(\rho-\epsilon)/s$。在所需 $C_f L$ 以后再留 $C_1 L$ 步，足够将半宽 $d^{-H}$ 缩至常数，其中 $H>\tau/3+1$ 固定。对 $n\le C_2 L$，令 $Z_{m,n}(y_j)$ 为[各阶密度 (5)](homolog.md#归一到固定柱)，
$$
          Y_{j,n}=\frac{p_{B_n}}{p_{B_n}+q_{j,B_n}}
                                      \sum_{m=1}^K Z_{m,n}(y_j).
$$
在混合律的任意指定有限 $v>1$ 阶，$\|Y_{j,n}\|_v\le C(1+n)^{3/2}|y_j|$。一次用[体积开根](circle.md)，高次用 $|y_j|^2 L^C\le C|y_j|$。由 (2) 取 $K$ 次，总变差给 $\|g_{j,n}-Y_{j,n}\|_1\le C(1+n)^C d^{\rho-\epsilon}$。在 $\rho$ 阶也有 $C(1+n)^C d^{1-\epsilon}$ 上盖，用输入 (1) 及 $|y_j|\le C d e^{\lambda|j|}$。前后两式在 $s$ 阶插值，幂趋于
$$
       1+(\rho-1)\frac{\rho-s}{s(\rho-1)}=\frac{\rho}{s}.
$$
于是 $n\le C_2 L$ 时有 $C(1+n)^{3/2}e^{\delta |j|}|y_0|+C d^\tau$，$\delta$ 可任意小，选择 (2) 时再留出损失吸收固定 $L$ 次幂。

对 $h=\lceil K_0 L\rceil\le n\le d^{-H}$，沿[整批补读 (6)–(7)](fraction.md#按完整网格盒补读)处理。$K_0$ 使分隔误差在 $s$ 阶小于 $d^\tau$，$C_2$ 覆盖 $C_b h/L$。取 $v_0=\min(2,s)$，$\delta<\min(\eta,3\log b/v_0)$，得
$$
       C(n/h)^{3/v_0}
                       (h^{3/2}e^{\delta|j|}|y_0|+d^\tau).
$$
因 $3/v_0\le3$，得到 (3)。对 $n>d^{-H}$ 直接用模一。若 $\rho\ge2$ 且 $2\le s<\rho$，上述论证将半宽次数直接给到 $3/2$，对 $s<2<\rho$ 也可先用任意较高于二的输出矩，但此时须相应调整 $\tau$。
