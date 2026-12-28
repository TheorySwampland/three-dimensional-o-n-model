# 任意单态模板的热主项与一致幂余量

**原格研究推导，待复核。** 取[远测试和统一消去](line.md#墙范数和远测试)的最近邻热键 $U$、$p_l$、$m_l$、$\ell_l$。$F$ 是任意内部 $O(2)$ 不变、全格中心化、支在 $Q_{r/2}$ 的有界读数。$r\ge2$。常数对 $r$ 及全部模板共同适用。原格上确界只需逐个有限，不进入下列费用。

## 结论

存在固定 $\xi>0$，使
$$
      \lambda(F)=\lim_{n\to\infty}\ell_n(F),\qquad
            |\lambda(F)|\le C\,m_r(F)/p_r
                                                                    \tag{1}
$$
定义同一线性泛函，$\lambda(U)=1$。对 $l\ge r$ 有
$$
  \boxed{\begin{aligned}
          m_l(F)&\le C\,\frac{p_l}{p_r}m_r(F),\\
          m_l(F-\lambda(F)U)
              &\le C(r/l)^\xi\,\frac{p_l}{p_r}m_r(F).
  \end{aligned}}                                                     \tag{2}
$$
$\xi$ 可取充分小，使 $d_0+\xi<3$，$d_0$ 来自[全轴相对幂 (3)](unit.md#全轴相对幂)。对可变模板也用原来的泛函逐个取值。固定模板的 $\lambda$ 与[相图研究的固定局部单态系数](../../../../phase-diagram/work/scalar/local.md)相同。

## 共有的起步尺度

固定充分大的整数 $K$。从 $n_0=Kr$ 起，取 $n_j=2^j n_0$。在原来的起点 $r$ 定义
$$
    c_n=\ell_n(F),\qquad G_n=F-c_n U,\qquad B_n=N_n(G_n).
$$
[远测试 (1)](line.md#墙范数和远测试)及 $m_l(F)\lesssim m_r(F)$ 给
$$
                  |c_{n_0}|+B_{n_0}\le C_K m_r(F)/p_r .
$$
$\ell_n(G_n)=0$，故对 $n\le k\le2n$，按[消去 (2)](line.md#统一消去)有
$$
    m_k(G_n)/p_k\le\omega(n/r) B_n,\qquad
           |c_k-c_n|\le C\omega(n/r)B_n .
$$
将 $N_{2n}(G_n)$ 的最大值分成 $k\le n$ 和 $k>n$ 两部分，再加上 $(c_n-c_{2n})U$。由同一起点的 $N_{2n}(U)\le C$，
$$
             B_{2n}\le \big(2^{-\alpha}+C\omega(n/r)\big)B_n .
$$
先选 $0<\xi<\alpha$，再把 $K$ 取足够大，使括号至多 $2^{-\xi}$。在 $n_j$ 求和并补倍间得到共同极限及
$$
        |\ell_k(F)-\lambda(F)|
                 \le C(r/k)^\xi m_r(F)/p_r\qquad(k\ge Kr).
                                                                    \tag{3}
$$
因 $\lambda$ 是 $\ell_k$ 的全整数极限，不依赖模板放入哪个起始盒。由 $G_n$ 的估计与[本原热键 (5)](unit.md#真壁及导数)得 $l\ge Kr$ 的 (2)。$r\le l<Kr$ 用外向比较、(1) 和固定倍率的可比性即可。$m_r(F)=0$ 的情形从外向比较直接得出。

## 多槽应用

若 $r_i$ 随 $n$ 变化，$r_i=o(n)$，以 $F_i$ 表第 $i$ 个模板，放在 $x_i$，任意两槽的格距至少 $c n$。令 $A_i=m_{r_i}(F_i)/p_{r_i}$。则对固定槽数，
$$
 \left|\mathbb E\prod_i F_i(x_i)
       -\left(\prod_i\lambda(F_i)\right)\mathbb E\prod_i U(x_i)\right|
   \le C\,\prod_i(A_i p_n)\sum_i(r_i/n)^\xi .
                                                                    \tag{4}
$$
可另有固定个互离的普通磁槽，每个按 $b_n$ 除。确实逐槽展开差，所有项先在半径 $\lfloor c' n\rfloor$ 各自真壁作预测，$c'$ 充分小。由[分片切盒](../stress/volume.md#一张切口的代价)，同时预测后绝对积分只付各自由盒一阶乘积和固定常数。套 (1)–(2) 和热键、磁腿各自的[壁费用](unit.md#分离点核与位置导数)即得。该论证也允许若干模板已改为 $F_i-\lambda(F_i)U$，每个这样的槽各付自己的 $(r_i/n)^\xi$，无须只取其中一个。

由 (4) 及[逐聚点热核](unit.md#逐聚点结论)，任一键方向与任何固定格步平移的中心化热键都有系数一。对有界局部模板先取内部平均再中心化可延拓 $\lambda$。在固定支撑下 (4) 以单根远热键配对就定出该系数，因此与按真球外预测取得的原有局部系数一致。以上没有给任意增长模板的未预测二阶矩作上盖。
