# 盒位峰若向外逃，归一后的标签须在指数高处

**研究推导，待复核。** 用[实际增量](lot.md)和[完整鞅分解 (1)](parcel.md#一份分解)，共同窗口按固定倍 $L=\log(e/d)$ 留出。两侧皆为真实链，$p>1$ 任意固定，$a\ge4$。不使用 $\Delta_*$。设当前层取得半宽 $N$ 上的一份峰，具体为
$$
                       \|g_{B_N}\|_{p,\mu}
                                         \ge c_0 d(1+N)^a ,         \tag{1}
$$
其中 $c_0>0$ 固定。还允许先选取相对时间的折扣峰，在该处重新编号并用该处的上盖取 $d$，只须相应前史留足。在固定不动场上归一极限是否非零与本页的有限格证明无关。

## 指数门槛

有固定 $C$ 使 $N\le C L$。若 $N\to\infty$，则对每个 $\varepsilon>0$ 存在 $c_\varepsilon>0$，使
$$
 \boxed{\begin{aligned}
        E_\mu[|g_{B_N}|^p\mathbf1_{\{|g_{B_N}|
                                  \le d\,e^{c_\varepsilon N}\}}]
                              &\le \varepsilon\|g_{B_N}\|_{p,\mu}^p,\\
          \mu\{|g_{B_N}|>d\,e^{c_\varepsilon N}\}
                              &\le e^{-p c_\varepsilon N/2}.
 \end{aligned}}                                                      \tag{2}
$$
尤其在同一峰上，对任意 $r>p$，
$$
        d_{r,a}(0)\ge c_r e^{c_r N}d,\qquad
        \left\|\frac{g_{B_N}}{d(1+N)^a}\right\|_{1,\mu}
                                                  \longrightarrow0 .
                                                                    \tag{3}
$$
第一条随 $r$ 的常数不必统一。它把任一较高矩过大的可能性定量地与峰半宽联系起来。

由模上盖，先有 $N\le C d^{-1/a}$。按[整批覆盖数](../equator/sparse.md#结论)取 $h_0=\lceil C_1 L\rceil$，$p>2$ 时用[平方和版本](parcel.md#保留原盒权时的步差)，记 $p_*=\min(p,2)$。对 $N\ge h_0$ 得
$$
           c_0 d(1+N)^a\le
                           C d (N/h_0)^{3/p_*}(1+h_0)^a ,
$$
已选 $C_1$ 充分大，向粗走 $O(L)$ 步即可。因此 $N\le C L$。现在令 $h=\lfloor\theta N\rfloor$，$\theta>0$ 充分小固定。将[主项 (1)](parcel.md#一份分解)的 $p$ 阶估计代入，得
$$
   \|G\|_p\le C \theta^{a-3/p_*}d(1+N)^a,\qquad
                \|E\|_1\le C_\theta d e^{-c_\theta N}.
$$
先按 $\varepsilon,c_0$ 选定 $\theta$。对给定 $T>0$，按 $|g|\le2|G|$ 与其补集分开，有
$$
        E_\mu[|g|^p\mathbf1_{\{|g|\le T\}}]
                  \le 2^p\|G\|_p^p+2T^{p-1}\|E\|_1 .
$$
取 $T=d e^{c_\varepsilon N}$，$c_\varepsilon(p-1)< c_\theta/2$，即得 (2) 首式。次式由[折扣上盖 (1)](lot.md)和 Markov 得到。第一条 (3) 在 $|g|>T$ 上用 $|g|^r\ge T^{r-p}|g|^p$，再付 $N$ 的固定次幂。末条可用 (2) 和 Hölder，或直接用[低于原矩的上盖 (2)](parcel.md#保留原盒权时的步差)。

## 同一祖先的两份输出

仍取 $N\to\infty$，沿任一具有共同窗口的峰。可取一枚有号事件 $\Gamma=\Gamma_N$，只用 $B_N$，$\epsilon=\pm1$ 和 $d e^{c N}\le t\le1$，使
$$
 \begin{gathered}
       t\le\epsilon g_{B_N}\le2t\quad\text{在 }\Gamma,\qquad
       \alpha=\mu_{B_N}(\Gamma)\le e^{-c N},\\
               t^p\alpha\ge \frac{c}{(1+N)^3}
                                        d^p(1+N)^{ap}.             \tag{4}
 \end{gathered}
$$
这是按 (2) 的门槛取 $\varepsilon=1/2$ 后对正负号和二倍区间求和。区间数可取 $C(1+N)^3$，不必以 $L$ 作上盖。事实上每个可取的原子有概率至少 $e^{-C(1+N)^3}$，故 $|g|\le d(1+N)^a e^{C'(1+N)^3}$。若上端大于一，仍可直接截到一。由单点通道正底，所有串均可取。

固定任意 $k$，或令 $0\le k\le C_2\log(2+N)$，从第 $-k$ 层取全部祖先字母 $A$。定义
$$
      B_k(A)=\Pr\{\text{按共同的 }k\text{ 步通道得到 }\Gamma\mid A\}.
$$
该函数在两侧相同。任意 $p$ 阶峰上均有
$$
        \boxed{\qquad E_{\mu_{-k}} B_k^2
                              \ge (1+N)^{-C_3}\alpha.\qquad}        \tag{5}
$$
左端即在同一祖先上独立生成两份私有历史，末端同时命中 $\Gamma$ 的概率。事实上
$$
     t\alpha\le
         |E_{\mu_{-k}}g_{-k,B_{C b^k N}} B_k|
                  \le C d e^{\lambda k}(1+b^k N)^a \|B_k\|_{p'} .
$$
据 (4)，$\|B_k\|_{p'}^{p'}\ge (1+N)^{-C}\alpha$，$p'=p/(p-1)$。若 $p'\ge2$，用 $0\le B_k\le1$ 即得 (5)。若 $p'<2$，在一阶和二阶之间插值，$E B_k=\alpha$，所得仍只是改变多项式的幂。由此存在 $C_4$ 使
$$
       \mu_{-k}\{B_k\ge(1+N)^{-C_4}\}
                              \ge(1+N)^{-C_4}\alpha .
$$
因为 $E[B_k^2\mathbf1_{B_k<a}]\le a\alpha$。该结论没有要求对所有祖先指定一组相同的私有数。它同时说明，若能对这类事件在某个允许的祖先深度给出
$E_{\mu_{-k}} B_k^2=o((1+N)^{-C_3}\alpha)$，
该半宽峰即被排除。尚未排除在给定很细的真实角以后仍能高概率辨认的指数小事件。

## 不损半宽因子的读法

还可在 (2) 内直接取
$$
        f=\mathbf1_{\{|g|>d e^{c_\varepsilon N}\}}
                    \operatorname{sgn}(g)
                              |g|^{p-1}/\|g\|_{p,\mu}^{p-1}
$$
其中 $\varepsilon=1/4$。有 $\|f\|_{p'}\le1$、$\|f\|_1\le e^{-cN}$，且
$$
            \|E[f\mid A]\|_{p',\mu_{-k}}
                        \ge c' b^{-ak}e^{-\lambda k}.
$$
与 (5) 一样，只须把 $\Gamma$ 的指示换成 $f$，此时 $E[g f]\ge (3/4)\|g\|_p$，故右端不再付 $N$ 的负幂。特别在 $p=2$ 时，两份独立输出上相乘的平均下界为 $c''b^{-2ak}e^{-2\lambda k}$。这一版保留了稀有记录上各个高度的原权。
