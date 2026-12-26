# 所有偶阶总角流的首项和超二次增压的近三次下界

研究推导，待复核。固定有限 $N\ge2$，三维最近邻单位球面，逆温度在有序集的任意紧区间。记
$$
        R=h^{-1/2},\qquad m=m_*(\beta),\qquad
        \rho=\rho_*(\beta),\qquad \lambda=m/\rho.
$$
$c_{2j}(h)$ 是[总时间角流](slope.md)在正场 $hX$、零偏移时的每体积累积量，$X$ 是角流平面内的一根轴。$\mathcal P(\mu,h)$ 是在同一平面加化学势后的体增压，$g(\mu)=\mathcal P(\mu,0)$，$e=g^*$。

## 结论

对每个固定 $j\ge1$，先在有限盒求角流累积量后取体极限，有
$$
  \boxed{\quad
    c_{2j}(h)=\rho\mathbf1_{\{j=1\}}
       +\frac{(2j)!(N-2)}{12\pi}
           \binom{3/2}{j}(\lambda h)^{3/2-j}
       +O_{j,\epsilon}(R^{2j-13/4+\epsilon}).
       \quad}                                                       \tag{1}
$$
允许同取任意固定阶 $\beta$ 导数。$j=1,2$ 分别与[刚度修正](../thermal/correction.md#结论)及[条件角流的第四阶](gradient.md#结论)一致。若 $N\ge3$ 则第六累积量在充分小场严格为负，以后主项交替变号。第四阶正性不能直接逐阶延用。

对所有 $N\ge2$ 及任意固定 $\delta>0$，有
$$
 \boxed{\quad
     \mathcal P(\mu,h)
        =m h+\frac{\rho\mu^2}2
          +\frac{(\lambda h)^{3/2}
                         +(N-2)(\lambda h+\mu^2)^{3/2}}{12\pi}
          +O_{\delta,\epsilon}(R^{-13/4+\epsilon})
        \qquad (|\mu|\le R^{-1-\delta}).
      \quad}                                                        \tag{2}
$$
这里是未截断的真实联合压强，未主张余项可直接作温度微分。特别地，若 $N\ge3$，对任意 $\eta>0$，充分小的 $|\mu|,|v|$ 有
$$
  \boxed{\quad
      g(\mu)\ge\frac{\rho\mu^2}2+c_\eta|\mu|^{3+\eta},\qquad
      e(v)\le\frac{v^2}{2\rho}-c'_\eta |v|^{3+\eta}.
        \quad}                                                       \tag{3}
$$
这把[两个正场割线](beyond.md)的 $16/5$ 换成任意大于三的实数。未给出三次项的系数，也未把 (2) 扩到 $\mu/\sqrt h$ 固定非零时。估计在有序集内部给出，不能把常数用到尚未排除的有限右端。

## 角阶等于频率阶的项

按[一条慢实角 (3)](gradient.md#用一条慢实角测总角流)，在真实场方向使用实角 $t\cos(k x_1/R)$，以 $\mathcal F_h(t,k)$ 记每点对数配分。先对非零频率保留总动量为零的项，再在 $k=0$ Taylor 展开。对每个 $j\ge1$，
$$
       [k^{2j}]\partial_t^{2j}\mathcal F_h(0,k)
           =(-1)^j b_j R^{-2j} c_{2j}(h),
                       \qquad b_j=2^{-2j}\binom{2j}j .
                                                                    \tag{4}
$$
因为真实角移到时间键后，各次微分得到一个梯度乘子。最低频率阶取每条腿乘子的一次项，$b_j$ 是 $\sin^{2j}$ 的周期平均。实角的特征函数贡献 $(-1)^j$。固定正场的相对位置和绝对收敛，故可在每个固定阶读出零频。

将[慢变场的固定阶修正 (1)](../thermal/fluctuation.md#结论)用于 (4)，左侧用到的系数及固定阶频率导数均为
$$
       h[\mathcal F_*+R^{-1}\mathcal F_1
                             +O_\epsilon(R^{-5/4+\epsilon})]
$$
的对应导数。沿用[第四阶计算](gradient.md#第四阶中的消去)，缩放坐标 $y$ 上 $u=t\cos(k y_1)$，最优角 $w$ 满足
$$
           (-\rho\Delta+m)(w-u)
                  =\rho\Delta u+m[(w-u)-\sin(w-u)] .
$$
在 $w-u$ 的 $t^d$ 系数中至少带 $k^{2d}$。一次项直接成立，以后每个乘积都保留这一性质，左侧逆算子是频移为 $k$ 的有限倍时的光滑乘子。由反号对称只需奇数 $d$。

因此经典项 $m\cos(w-u)-\rho|\nabla w|^2/2$ 中，角的次数恰好等于频率次数的非常数项只有 $-\rho|\nabla u|^2/2$。在切向热核中，平面内一份势及平面外的 $N-2$ 份势分别为
$$
           m\cos(w-u),\qquad m\cos(w-u)-\rho|\nabla w|^2 .
$$
非常数项中相同次数只来自平面外的 $-\rho|\nabla u|^2$。所有其余项的频率次数都严格高于角次数。平面适配的切向架联络为零，故为取 $t^{2j} k^{2j}$，在平面外势中插入恰好 $j$ 次 $-\rho|\nabla u|^2$，热核乘子中的其余频移取零。平面内无贡献。

由[常势的热核计算](../thermal/fluctuation.md#切向算子)，每根平面外轴取相同次数相当于读取
$$
                \frac1{12\pi}
                   \operatorname{Av}(\lambda-|\nabla u|^2)^{3/2}.
$$
相应系数为 $(-1)^j b_j\binom{3/2}{j}\lambda^{3/2-j}/(12\pi)$。与 (4) 比较即证 (1)。以上只用固定阶的热核导数，共同动量从周期先取，再连续延拓。此论证包括 $\beta$ 导数，因为真实场波的输入已有该结论，且有序紧区间上 $m,\rho$ 光滑并一致正。

## 小于场质量幂次的真实偏移

应用[折线的联合压强展开 (1)](slope.md#结论)，取 $B=4$ 和充分大的固定截断阶数 $n$。在每项代入 (1)，因 $|\mu|R\le R^{-\delta}$，置换误差合计为 $O_{\delta,\epsilon}(R^{-13/4+\epsilon})$。再按需将 $n$ 增大，有限个主项可换为 $(\lambda h+\mu^2)^{3/2}$ 的二项展开，余项至多 $O(R^{-4})$。无偏移项用[有序区压强 (2)](../thermal/correction.md#结论)，即得 (2)。

最后设 $N\ge3,\ 0<\eta<1/2$，置 $H=|\mu|^{2-2\eta}$。在 (2) 中取 $\delta=\eta/2$，因为 $|\mu|\le H^{(1+\delta)/2}$，故
$$
          \mathcal P(\mu,H)
                    \le mH+\rho\mu^2/2+C H^{3/2}.
$$
由 $g(\mu)\ge\rho\mu^2/2$ 和实场方向凸性，对每个 $0<h\le H$ 有
$$
     \mathcal P(\mu,h)-g(\mu)\le h[m+C\sqrt H].
$$
用[实场下界](ramp.md#结论)和 $\rho(h)\ge\rho+c\sqrt h$，得到
$$
       g(\mu)\ge \rho\mu^2/2+c'\mu^2\sqrt h-C h\sqrt H .
$$
取 $h=c_0 \mu^4/H$，$c_0$ 固定充分小，即为 (3)。较大的 $\eta$ 由此自动得到。共轭结论与[较粗的割线下界](beyond.md#同平面实场的割线)相同。
