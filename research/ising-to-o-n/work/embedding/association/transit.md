# 跨越一段任意长的磁化率平台

取与[一访概率的局部下界](dwell-ratio.md)相同的 XY 自由态和 $\alpha_i,w_i,M_i$。记
$$
 X_R=\sum_{Q_R}G,\qquad Y_R=\sum_{Q_R}K,\qquad
 D_i=2^{-3i/2}X_{2^i},\qquad
 \tau_i^*=\frac{\alpha_i}{D_i},\qquad t_i^*=\frac{a(2^i)}{g(2^i)}.
$$
上标星仅表示下标读作二进尺度编号。固定 $0<q<2\lambda<1$，定义
$$
 B_{i,n}^2=1+\sum_{j\ge0}
                2^{-q(i-j)_+-q(j-n)_+}(\alpha_j^2+w_j),\qquad
 D_{i,n}^*=\max_{i\le j\le n}D_j .
$$

## 结论

令 $n\ge i+8$，$i\ge 10$。只要求外端有 $g(2^n)\ge b\, X_{2^n}/2^{3n}$，$b>0$。当 $B=B_{i,n}<\infty$ 时有
$$
 \boxed{\qquad
   t_n^*\ \ge\
      \frac{c}{[(1+n-i) B]^p}
        \min\left(\tau_i^*,\frac{1}{D_{i,n}^*}\right)
      \ \ge\
      \frac{c\,\tau_i^*}{(1+n-i)^p B^{p+1}}\,
                         \frac{D_i}{D_{i,n}^*}.
 \qquad}                                                        \tag{1}
$$
常数 $c>0,\ p<\infty$ 可依赖 $b,q,\lambda$ 与温度，中间没有任何尺度正则性条件。尤其当
$$
                 Y_R=R^{o(1)},\qquad
                 X_{2^j}\le C_0\,2^{\rho(j-i)} X_{2^i}
                      \quad (i\le j\le n),\qquad \rho\le3/2,          \tag{2}
$$
若内端也满足同一 $g$ 下界，则
$$
                            t_n^*\ge 2^{-o(n)}t_i^* .                 \tag{3}
$$
这里 $C_0$ 固定，$o(n)$ 可对内端 $i$ 一致选取。事实上 $D_{i,n}^*\le C_0D_i$，$\tau_i^*\ge b t_i^*$，且由[一访平方和比较](../../xy-threshold/dormant/residence.md#盒和与检测)有 $\alpha_j^2+w_j\lesssim Y_{2^j}$，所以 $B_{i,n}=2^{o(n)}$。这一结论可以越过长度与 $n$ 同阶的慢增长区间。若有很多短区间，(3) 的损失不应在未经估计时反复相乘。

## 取最后一个仍有信号的尺度

写 $N=1+n-i$。由[有限链的跨壳比较 (3)](finite-loss.md#平均窗口)，$i\le l\le n-3$ 时
$$
 1\le C_b\left[
     \frac{t_n^*}{\tau_l^*}
     +\alpha_{l-4}\sum_{j=0}^{l+2} 2^{-3(l-j)/2}\alpha_j
     +\sum_{j\ge l}2^{-(j-n)_+}\alpha_j^2
            \right].                                               \tag{4}
$$
这里近处保留乘积，未用两个平方项取代它。由 $B$ 的定义，近处的和至多 $C_qB$。取小常数 $\epsilon>0$，选最小整数 $J\ge1$ 使 $2^{-(1-q)J}B^2\le\epsilon$，则 (4) 最后一项中 $j>n+J$ 的部分至多 $\epsilon$，且 $2^J\le C_{\epsilon,q} B^{2/(1-q)}$。

在 $i-4\le k\le n+J$ 中选取满足
$$
                    \alpha_k\ge u=\frac{\epsilon}{N B}
$$
的最大 $k$。若不存在，取 $l=i$，(4) 的近项至多 $C_q B u$，尾项至多 $\epsilon+(N+J)u^2$。由于 $J\lesssim_q 1+\log(B/\epsilon)$，固定 $\epsilon$ 充分小即得 $t_n^*\gtrsim \tau_i^*$。

若 $k\ge n-7$，可直接得到 $\alpha_n\ge c(N B)^{-p_1}$。当 $k\ge n$，这是因为 $a$ 不增，所以 $\alpha_n\ge 2^{-3J/2}\alpha_k$。当 $n-7\le k<n$，用[局部下界 (1)](dwell-ratio.md#结论)，注意 $M_k\lesssim B$，只移动至多七个指标。此时由 $t_n^*\gtrsim \tau_n^*$ 得到 (1)。

余下 $i-4\le k\le n-8$。取 $l=k+5$，则 $i\le l\le n-3$，且 $\alpha_{l-4}<u$。故 (4) 中近项与尾项同第一种情形一样小，$t_n^*\gtrsim\tau_l^*$。另一方面因 $q<2\lambda$，对这个 $k$ 有 $M_k\lesssim B$，局部下界给 $\alpha_l\ge c (N B)^{-p_2}$。用 $D_l\le D_{i,n}^*$ 即得第一步下界。第二步只需 $\tau_i^*D_i=\alpha_i\le B$。

(4) 的近项只要求最后一个大信号之后的第一个尺度足够小。若先将这一项放大为过去若干尺度的加权平方和，就要额外平移与 $\log B$ 同阶的指标，无法直接使用固定倍数的局部比较。
