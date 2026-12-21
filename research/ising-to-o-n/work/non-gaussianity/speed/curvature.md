# 在磁窗精度附近检测正曲率

**研究稿，待复核。** 取[厚壳读数](../posterior/shell.md)的临界 XY 自由态、固定正时间磁窗 $U=Z_R(w)$ 和给定全部真过去的条件期望 $P$。令
$$
 A_R=2+\max_{1\le j\le R} X_j/j^{3/2},\qquad
 \Gamma_R=A_R^4 \log^{3/2}(2+R).
$$
下文 $b$ 始终为每个原始自旋实分量的精度。厚壳上用[重复停止 (5)](repeat.md#带噪分隔)代替最短路的互信息界。

## 更弱精度的厚壳

固定 $\delta,\eta>0$，令
$$
 D=\{-\delta R\le x_1\le0,\ |x'|_\infty\le MR\},\quad
 S=(s_x)_{x\in D},\qquad Y_b=\sqrt b\,S+Z
$$
且 $Z$ 是独立标准高斯。若 $0<b\le1$，$b X_R/\Gamma_R\to\infty$，则存在与 $R,b$ 无关的 $M,B,C$ 及 $D$ 上的真自旋读数 $V$，使 $|V|\le B$、$\|V-PU\|_2\le\eta$，且
$$
 \boxed{\qquad
      \mathbb E\,\operatorname{Var}(V\mid Y_b)
              \le C\left(\frac{\Gamma_R}{b X_R}\right)^{4/3}.
 \qquad}                                                            \tag{1}
$$
这里没有高斯极限假设。

沿用[原厚壳构造](../posterior/shell.md#多个互不相交的壳)的嵌套长方体 $D_i$，$0\le i\le L=\lfloor aR\rfloor$，$a>0$ 固定充分小，$D_{i+h}=D_i+Q_h$ 于 $i+h\le L$。此时 $M_i=\mathbb E[U\mid s_{D_i}]$ 满足 $\|M_i-PU\|_2\le\eta/4$。取
$$
       h=\left\lceil K A_R^2 b^{-2/3}\log(2+R)\right\rceil,
             \qquad n=\lfloor L/h\rfloor .
$$
由 $X_R\le A_R R^{3/2}$，有 $h/R\lesssim_K (\Gamma_R/(bX_R))^{2/3}\to0$。令 $i=0,h,\ldots,(n-1)h$，$Y^{(i)}$ 为 $D_{i+h}\setminus D_i$ 的记录，$T_i=\mathbb E[U\mid Y^{(i)}]$，$T_i'=\mathbb E[U\mid Y^{(i)},s_{D_i}]$。由[重复停止 (5)](repeat.md)，
$$
 I(s_{\operatorname{supp}w_R};s_{D_i}\mid Y^{(i)})
      \le C R^9 \exp[-c (b h^{3/2}/A_R^3)^{2/3}]
      \le C R^9 \exp[-c K\log(2+R)] .
$$
取 $K$ 充分大，可使 $\|T_i'-T_i\|_2\le R^{-10}$，这里用条件 Pinsker 和 $\|U\|_\infty\lesssim R^{3/2}$。

余下步骤给出同一个确定读数。由投影恒等式及 $\|T_i\|_2\le\|M_{i+h}\|_2$，
$$
        \sum_i\|T_i-M_i\|_2^2
               \le \sum_i(\|M_{i+h}\|_2^2-\|M_i\|_2^2)+o(1)\le C .
$$
把 $T_i$ 投影到固定的大复圆盘后平均，记平均为 $\mathcal W$，再取 $V=\mathbb E[\mathcal W\mid S]$。$\|U\|_4$ 有界，选大圆盘后由上述平方和得 $\|V-PU\|_2\le\eta$。给定 $S$ 各项噪声独立，每项条件方差可由与投影后 $M_i$ 的均方差控制，故 $\mathbb E|\mathcal W-V|^2\le C/n^2$。用 $\mathcal W$ 预测 $V$ 即得 (1)。

## 接近磁窗精度的分位数

再假设沿所取半径有 $X_r/X_R\lesssim(r/R)^{3/2}$ 于 $r\le R$，所有归一磁场子列极限高斯，且
$$
                \liminf_R\|(P-L)U\|_2>0 ,
$$
这里 $L$ 表示到过去自旋及其共轭的闭线性包的投影。记
$$
 C_t(y)=\operatorname{Cov}(S\mid Y_t=y),\qquad
 K_R(t)=\inf\{k\ge0:\Pr(t\|C_t(Y_t)\|_{\rm op}>k)\le R^{-5}\}.
$$
固定 $\delta$，$M$ 充分大，则有 $T_R\to\infty$，$T_R\le\log R$，使每列 $0<b_R\le1$、$b_R X_R/\Gamma_R\to\infty$ 满足
$$
 \boxed{\qquad
       \int_{T_R/X_R}^{b_R} K_R(t)\,\frac{dt}t
                   \ge \frac43\log\frac{b_R X_R}{\Gamma_R}-C .
 \qquad}                                                            \tag{2}
$$

事实上由[后验预测](../posterior/prediction.md)可选同一个 $T_R$，使 $PU$ 在 $Y_{T_R/X_R}$ 下的均方预测误差有正下界。取 $\eta$ 足够小，固定 (1) 中对应 $b_R$ 的 $V$，写 $q(t)=\mathbb E\operatorname{Var}(V\mid Y_t)$。则 $q(T_R/X_R)\gtrsim1$。按[分位数微分不等式](../posterior/excess.md#用高分位数控制衰减)，
$$
                  -q'(t)\le t^{-1}K_R(t)q(t)+C R^{-2}.
$$
积分后用 (1)，其中 $b_R R^{-2}$ 也可由其右端吸收，因 $b_R\le1$、$X_R\le A_R R^{3/2}$。得到 (2)。

特别地，若 $A_R=R^{o(1)}$，可选任意满足
$$
        \log\Gamma_R=o(\log H_R),\qquad
          \log H_R=o(\log R)
$$
的 $H_R$，例如 $\log H_R=\sqrt{\log\Gamma_R\log R}$。取 $b_R=H_R/X_R$，由 (2) 的区间平均，有某个确定的
$$
          T_R/X_R\le t_R\le H_R/X_R=R^{-3/2+o(1)}
$$
使
$$
 \boxed{\quad
 \Pr\!\left\{
    t_R\|C_{t_R}(Y_{t_R})\|_{\rm op}\ge 4/3-o(1),\
    \|\sqrt{t_R}\,Y_{t_R}\|_\infty\le C\sqrt{t_R\log R}
                   \right\}\ge\tfrac12 R^{-5} .
 \quad}                                                             \tag{3}
$$
这里 $X_R\asymp A_R R^{3/2}$ 由向内增长和 $A_R\to\infty$ 得到。阈值从分位数再下调一个趋零的正量，并用高斯尾界去掉 $o(R^{-5})$ 的异常场即可。报告对数密度的 Hessian 是 $t_R C_{t_R}-I$，故有方向具有至少 $1/3-o(1)$ 的正曲率。

若 $A_R\lesssim(\log R)^d$，取 $H_R=(\log R)^p$、$p>4(4d+3/2)$，同一计算给出 (3) 中阈值改为 $\frac43(1-(4d+3/2)/p)-o(1)>1$。这时只须比磁窗精度高一个确定的对数幂。

[原弱场检验](../posterior/excess.md)在上指数为 $3/2$ 时已经得到 $4/3$，但对按幂缩小的上端点 $b_R$ 需要牺牲阈值。这一点在 (3) 中可去掉。若所有极限高斯且无纯接触协方差子列，[远端传递](../../large-charge/outerleg.md)和[上纪录预测秩](../spectrum/rank.md)给出上述情形。未证明正曲率必须出现在典型报告上，也没有得到该分位数的上界。
