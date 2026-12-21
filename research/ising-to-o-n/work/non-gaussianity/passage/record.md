# 对称一维过程的新高点落在窄窗内的概率

**推导，待复核。** 令 $Z$ 是从零出发、右连续且有左极限的实 Lévy 过程，特征函数为
$$
              \mathbb E e^{i\xi Z_t}=\exp[-t\psi(\xi^2)] ,
$$
其中 $\psi$ 在非负轴上非负递增，$\psi(0)=0$，$\psi(x)>0$ 于 $x>0$。这里只用对称性和独立平稳增量。对 $0<h\le D/4$，令 $L(y,h)$ 表示存在时刻 $s\ge0$ 使
$$
               \sup_{v<s}Z_v\le y,\qquad |Z_s-y|\le h.
$$
以下对这个事件可一律用外概率。记 $L(y,0)$ 为同一条件中要求 $Z_s=y$。则每个固定 $C_0>1$ 有
$$
 \boxed{\quad
   \frac1D\int_{D/C_0}^{C_0D}\Pr\{L(y,h)\}\,dy
       \le C_{C_0}\frac hD
            \sqrt{\frac{\psi(h^{-2})}{\psi(D^{-2})}} .
 \quad}                                                             \tag{1}
$$
因而若 $a=\lim_{x\to\infty}\psi(x)/x$ 存在，精确命中 $L(y,0)$ 的同一平均概率至多
$$
                      C_{C_0}\frac{\sqrt a}{D\sqrt{\psi(D^{-2})}}.   \tag{2}
$$
估计对所有未来时间同时成立，不对首次接近以后是否有返回作限制。下面给出所需的极值分解及短窗证明。

## 指数时间内的最大值

令 $\mathbf e_\lambda$ 为独立的指数时钟，速率 $\lambda>0$，取
$M=\sup_{0\le s\le\mathbf e_\lambda}Z_s$、$F_\lambda(z)=\mathbb E e^{-z M}$。则对 $t>0$，
$$
  c\,\sqrt{\frac\lambda{\lambda+\psi(t^2)}}\le F_\lambda(t)
                      \le C\,\sqrt{\frac\lambda{\lambda+\psi(t^2)}} . \tag{3}
$$

先在间距 $\Delta$ 的网格上取样，$N=\lfloor\mathbf e_\lambda/\Delta\rfloor$，$\Pr(N=n)=(1-r)r^n,\ r=e^{-\lambda\Delta}$。记网格上的最大值为 $M_\Delta$，其变换为 $F^\Delta$。取第一次达到最大值的序号 $k$，反读它以前的增量，所得 $k$ 步的全部非空部分和严格为正；其后的 $n-k$ 步各部分和非正。反之这两件事就确定该序号。按 $(1-r)r^kr^{n-k}$ 求和得到 $M_\Delta$ 与 $Z_{N\Delta}-M_\Delta$ 独立。反读所有增量，后一个变量与网格最小值同律，故由对称性与 $-M_\Delta$ 同律。这给出
$$
        |F^\Delta(it)|^2=(1-r)/(1-r e^{-\Delta\psi(t^2)}).
$$
再记 $\kappa$ 为网格上第一次严格超过零的序号。以 $\mu(dx)=\mathbb E[r^\kappa\mathbf1_{\{\kappa<\infty,\ Z_{\kappa\Delta}\in dx\}}]$、$p=\mu((0,\infty))<1$，由几何分布无记忆性及未来增量独立，
$$
                 \frac1{F^\Delta(z)}
          =1+\frac1{1-p}\int_0^\infty(1-e^{-zx})\,d\mu(x)
                                    \qquad(\Re z\ge0).
$$
于是 $|1/F^\Delta(it)|\le C/F^\Delta(t)$，因为 $|1-e^{-iw}|\le C(1-e^{-w})$ 于 $w\ge0$。

为得反向，先注意不能仅以 $1-\cos w$ 在零点的二次项控制 $1-e^{-w}$。将 $x\ge 1/t$ 部分用
$t^{-1}\int_0^t(1-\cos(ux))\,du=1-\sin(tx)/(tx)\ge c$ 控制。$x<1/t$ 部分的 $1-e^{-tx}$ 则至多 $C\sin(tx)$，把负半波的可能损失用已经控制的大 $x$ 部分支付。由此
$$
  \frac1{F^\Delta(t)}\le C \sup_{0\le u\le t}|1/F^\Delta(iu)|
                           = C|1/F^\Delta(it)|.
$$
最后等式用 $\psi$ 单调。送 $\Delta\downarrow0$，网格最大值趋于 $M$，因为路径右连续且独立指数时间几乎必然不是跳时。上面三式给 (3)。

## 过线以后再等剩余的指数时间

取 $y>2h$，令 $\tau_y$ 是首次进入 $(y-2h,\infty)$ 的时刻。$L(y,h)$ 蕴含
$$
             \tau_y<\infty,\qquad y-2h\le Z_{\tau_y}\le y+h .
$$
这也给出了可测的上界事件。对独立指数时间考虑 $\tau_y<\mathbf e_\lambda$ 且 $Z_{\tau_y}\le y+h$，记此事概率为 $p_\lambda(y)$。给定该次进入以前的资料及位置，在余下时段内的最大值增量是独立的 $M$ 副本，且总最大值是 $Z_{\tau_y}$ 加此增量，因为进入之前最大值至多 $y-2h$。这里只用独立平稳增量在停止时的延拓，也可将停止时刻向上取到二进网格，再用右连续性对有界连续柱测试取极限。故
$$
  p_\lambda(y) F_\lambda(1/h)
     \le e\,\mathbb E\big[\mathbf1_{\{M\ge y-2h\}}
                                     \exp(-(M-y)/h)\big].
$$
对 $y>2h$ 乘 $e^{-y/D}$ 积分。给定 $M$ 后右侧只积到 $y=M+2h$，费用至多 $C h e^{-M/D}$，由 $h\le D/4$ 即得。因此
$$
      \int_{2h}^\infty e^{-y/D}p_\lambda(y)\,dy
                          \le C h F_\lambda(1/D)/F_\lambda(1/h).
$$
以 (3) 估计右侧再送 $\lambda\downarrow0$，得到 (1)。若所需区间包含 $y\le2h$，这部分的长度直接由 $2h$ 控制。精确命中用任意 $h$ 的上界再送零得到 (2)。
