# 各荷的格点能量与绕数单原子

**原格推论，研究推导待复核。** 三维零场最近邻铁磁 XY，取 $\beta_\chi$。令时间周期为 $n\ge4$，横截面为边长 $n$ 的方形，可取周期或自由侧壁。记 $W$ 为穿过任一时间接缝的整数净流。$E_n(q)$ 是[相应横截面](../../lee/spectrum.md#传递算子)在无限长柱上的第 $q$ 荷相对真空最低能量。记
$$
   \Psi_n(q)=
     \begin{cases}
       q^{3/2},&1\le q\le n^2,\\
       n q\left(1+\log(q/n^2)\right),&q>n^2 .
     \end{cases}
$$
则常数可对所有 $n$、全部正整数 $q$ 及两种侧壁统一：
$$
 \boxed{\quad
      n E_n(q)\ \asymp\,
       n q[E_n(q)-E_n(q-1)]\ \asymp\,
       -\log\Pr(W=q)\ \asymp\,
       -\log\Pr(|W|\ge q)\ \asymp\,
       \Psi_n(q).
       \quad}                                                       \tag{1}
$$
特别，对立方环面及其压强有
$$
 \boxed{\quad
       \operatorname{Var}W\asymp1,\qquad
       H(n;n,n)\asymp1,\qquad
       0<c\le\Pi_n=n^3[p_n(0)-p(0)]\le C.
       \quad}                                                       \tag{2}
$$
因此[真压强前缀](bound.md)也有线性下界。这些双向**量级**没有断言任何定标常数收敛或磁场已经唯一。

## 上界所有荷的概率

用[全尺度标准柱界](bound.md)。先给任意 $v\ge1$ 的两个上界，
$$
       \log E e^{v W}\le
          \begin{cases}
             C v^3,&1\le v\le n,\\
             \beta_\chi n^3[\cosh(v/n)-1],&v\ge n .
          \end{cases}                                                \tag{3}
$$
第二式在全部 $v$ 都成立。确实把时间缝的虚偏移用流守恒分到全部时间边，再在自旋角积分取模，每条时间边至多另付 $\exp\{\beta_\chi[\cosh(v/n)-1]\}$。

第一式用[周期分段](../../continuity/charge-frequency.md#从小代价到大曲率)的任意长度版本。$v\ge n/100$ 时直接用第二式。否则取 $m=\lceil v\rceil$，时间分为 $m$ 段，长度 $l$ 相差至多一，$l\asymp n/m$。先将原虚偏移改成每段各在一张缝有 $v/m$ 的偏移。再给每个分割层的全部点与同一枚自由点之间加无偏移的强边。由[纯虚偏移的单调性](../../lee/potential.md#纯虚偏移的单调性)，这只增加配分比。送强度到无穷，各分割层锁到这枚公共角。给定此角，各段独立；各配分比由整体转角不变性不依赖公共角。有限图上原偏移保持在原边，归一的强边因子是圆周上的近似恒等核，极限可直接对连续的剩余积分取。

每段的端角配分比对数至多 $t_l[\cosh(v/m)-1]$，$t_l$ 是当前横截面的固定端曲率，见[两端角乘积](../../lee/phase/angle.md)。由[周期端片](../../continuity/winding.md#全部指数矩与固定端曲率)，半径取 $\lfloor l/16\rfloor$，分片后 $t_l\lesssim(n/l)^2\lesssim m^2$。自由侧壁可先补边。小的 $l$ 也可用裸界 $C n^2$。故总计 $C m^3$，得 (3)。

若 $q\le n^2$，取 $v=\epsilon\sqrt q$，$\epsilon>0$ 充分小。$v\ge1$ 时指数 Markov 给 $\Pr(W\ge q)\le e^{-c q^{3/2}}$。若 $q\ge n^2$，令 $x=q/n^2$，取 $v=n\epsilon(1+\log x)$。由
$$
   \cosh(\epsilon(1+\log x))-1
          \le C\epsilon^2(1+\log x)^2 x^\epsilon
          \le C'\epsilon^2 x(1+\log x),\qquad
                    0<\epsilon\le1/2 ,
$$
第二界给 $\Pr(W\ge q)\le e^{-c\Psi_n(q)}$。由对称性得到全部大荷的双侧尾界。

令 $K$ 为时间转移，$H_n=\log\operatorname{Tr}(K/\|K\|)^n$。由 (3) 在 $v=1$ 的结论，$E W^2\lesssim1$，再用[双盖恒等式 (2)](../../continuity/winding.md#双盖恒等式)和[实角二次上界 (3)](../../continuity/cumulant.md#四阶张量)，有
$$
             H_n\le-2\log E e^{\mathrm i\pi W/2}
                      \le(\pi^2/4) E W^2\le C .
$$
二者均适用于任意横截面。中性基态使 $\Pr(W=0)\ge e^{-H_n}\gtrsim1$，故在有限小荷区间内也能取 $\Pr(|W|\ge q)\le e^{-c\Psi_n(q)}$，减小 $c$ 即可。

## 平铺同一横截面

由[时间热迹按荷分层](../../continuity/winding.md#热迹和压强)，
$$
              \Pr(W=q)\ \ge\ e^{-H_n-nE_n(q)} .                    \tag{4}
$$
故 $n E_n(q)\ge c\Psi_n(q)-C$。要去掉常数项，按同一引用中的[两倍荷比较 (5)](../../continuity/winding.md#热迹和压强)有 $E_n(2q)\le4E_n(q)$。因 $\Psi_n(q)\ge q$，把 $q$ 乘足够大的一个固定二次幂再回代，得到 $nE_n(q)\gtrsim\Psi_n(q)$。

反向，当 $1\le q\le n^2$，在截面平铺 $q$ 个边长 $l=\lfloor n/\lceil\sqrt q\rceil\rfloor$ 的互不相交自由正方形，每个安放一单位荷。自由侧壁边长 $8r+1$ 时，一荷能量至多 $C/r$，由[标准柱下界与接线一荷](../../lee/series.md#化学势压强与横向质量)及[全尺度标准柱上界](bound.md)得到。任意边长 $l$ 的自由正方形取其内含的同阶 $8r+1$ 方形，故一荷能量至多 $C/l$，有界小边长可用单点链。于是
$$
                  E_n(q)\le C q/l\lesssim q^{3/2}/n .
$$
这里及上述内含比较都用[平铺的能量上界](../../large-charge/packing.md#平铺控制边际能隙)。具体是将同层荷任意分到不同位置，当前截面连通时该层字符乘中性基态在目标荷的首态上有非零投影。Ginibre 增边从独立小柱恢复整图后取轴向指数率即可。

当 $q\ge n^2$，将 $q$ 尽量均分到 $n^2$ 根互不相连的单点链。每链的荷 $k$ 为 $\lfloor q/n^2\rfloor$ 或其上取整，能量
$$
     \log[I_0(\beta_\chi)/I_k(\beta_\chi)]
               \le C k(1+\log k)\quad(k\ge1)
$$
只用 $I_k(\beta_\chi)\ge(\beta_\chi/2)^k/k!$。仍用平铺，得到另一支上界。由 (4) 即有所有单原子及双侧尾部的概率下界。最后由[整数荷凸性](../../lee/spectrum.md#傅里叶系数与凸性)，
$$
 E_n(q)\le q[E_n(q)-E_n(q-1)]\le E_n(2q)-E_n(q).
$$
因 $\Psi_n(2q)\lesssim\Psi_n(q)$，得 (1)。

一荷原子给 $\operatorname{Var} W\gtrsim1$。热迹至少有 $1+2e^{-nE_n(1)}$，这里指取对数之前。周期截面用 $H(n;n,n)\le\Pi_n$ 得 (2)。
