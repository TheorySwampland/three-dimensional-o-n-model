# 首次实际出界前时间的较强上界

采用[逐尺度估计 (1)](budget.md)的 $D,H,K,V$，令 $f$ 为非负光滑紧支窗，支在 $D$ 内；$g$ 为非负光滑紧支窗，支在 $\overline D$ 的外侧。$S$ 为从 $f$ 端走到真实格点首次出界为止的定标时间。仍取所引同一列及聚点。若在 $0<r\le1$ 有
$$
                   \Phi(r)\gtrsim r^p,\qquad 3/2\le p\le2 ,
$$
则
$$
 \boxed{\qquad
 \mathbb M_{fg}\{S\le t\}
  =
   \begin{cases}
       O(t),& p=3/2,\\
       o(t^{3/p-1}),&3/2<p\le2 ,
   \end{cases}
               \qquad t\downarrow0 .
       \qquad}                                                      \tag{1}
$$
特别由非零 Yukawa 质量谱总有 $p=2$，此时得到 $o(\sqrt t)$。与[单次近端截断](../process/initial.md)相比，这里在一次出界的时间区间两侧各加一段可见时间，把近端返回按照**实际回到近端的时间**分摊。$p=3/2$ 时，[逆核跳跃项](../process/initial.md#只计首次出界以前)在非单质量下给出相同的线性下界。

## 出界后的终点仍很近

先固定 $K$ 为包含 $f$ 支撑一个邻域的 $D$ 内紧集，$r_0$ 足够小。由 $r_j\lesssim\tau_j^{1/p}$，
$$
                       w_j\gtrsim\tau_j^{2-3/p}.
$$
置 $\beta=2-3/p$。对给定 $t\le\tau_0$，取 $n$ 满足 $\tau_{n+1}<t\le \tau_n$，有 $\tau_n\le4t$。这是因为 $\Phi(r)/\Phi(s)\le(r/s)^2$ 于 $s\le r$。按[逐尺度估计](budget.md#结论)在 $j<n$ 用环带，余下用 $B_n^*$，有
$$
     V_t(B_0^*)\ \lesssim\
       t^{2-\beta}\sum_{j=0}^n a_j(t/\tau_j)^\beta .                \tag{2}
$$
$\beta=0$ 时和有界。$\beta>0$ 时和趋零，由 $\sum_j a_j<\infty$ 和逐项收敛。$\beta=0$ 时还有
$$
       \boxed{\quad
       \lim_{k\to\infty}\limsup_{t\downarrow0}
                        t^{-2} V_t(B_k^*)=0 .
        \quad}                                                      \tag{3}
$$
因为同样的和只保留 $j\ge k$ 即可。

若 $x\in\operatorname{supp} f$ 而 $|x-y|\ge r_0$，去掉出界要求，用[热核尾界 (2)](budget.md#热核)，在 $0<l\le t$ 的质量为 $O(t^2)$。这一步允许 $y$ 在全空间。对端点窗不紧支的使用，可先在固定大球取极限，所用的只是非负核的积分及其尾界。于是，若 $V_\lambda^{\rm out}(x,dy)$ 指带 $e^{-\lambda T}$ 的真实出界桥终点核，去掉 (1) 型中段核记账的 $\alpha$，则
$$
 \int f(x)V_\lambda^{\rm out}(x,dy)\,dx
       =
       \begin{cases}
         O(\lambda^{-2}),&p=3/2,\\
         o(\lambda^{-3/p}),&p>3/2 .
       \end{cases}                                                  \tag{4}
$$
这里求的是包括 $dy$ 在内的总质量。可按 $e^{-\lambda T}=\int_T^\infty\lambda e^{-\lambda t}dt$ 直接积分，$t$ 大时未筛选总质量至多 $t\int f/\alpha$。

## 回到首次停止

由[首次出界变换 (3)](../process/initial.md#只计首次出界以前)，
$$
      \mathbb M_{fg} e^{-\lambda S}
         =\alpha^{-1}\langle f,(\mathcal L+\lambda)^{-1}g\rangle+
           \alpha\lambda \int f(x)V_\lambda^{\rm out}(x,dy)
                                              (Gg)(y)\,dx .
$$
这里 $\mathcal L=\psi(-\Delta)$。第一项因两窗分离是 $O(\lambda^{-2})$，第二项中 $Gg$ 有界。取 $\lambda=t^{-1}$，代入 (4) 即证 (1)。

## 没有更强短距幂时的一个判别

若仅有 $p=2$，(3) 不由上述求和自动推出。保留实际权时，一个充分条件是
$$
                         \sum_{j\ge0}a_j/w_j<\infty .
$$
这时 (3) 和 (1) 中的线性上界依然成立。由[时间窗式 (6)](budget.md#向同一批短返回收费)，只需在权 $1/w_j$ 下控制同一组近对角桥在时间 $[2\tau_j,5\tau_j]$ 内出界的总量。没有把对偶幂次在所有聚点上当成双边幂律。
