# Q1　无限路径的前缀律与变温

取 $N\ge3$。用[无限配对图](infinite.md)的 $\mathbb P_\beta$ 和[有限游走](return.md)的权 $w_\beta(\gamma)=\beta^l d_\beta(v)$，其中 $\gamma=(x=x_0,\ldots,x_l=y)$，$v$ 为计入首尾的访问记录。对任意有限支撑非负整数向量 $r$ 写
$$
 d_\beta(r)=\mathbb E_\beta\prod_z \frac{D_N(n_z)}{D_N(n_z+r_z)} .
$$
把原点取作 $x$。对每一条过 $x$ 的双向无限路径，每次访问取两个方向，记前 $l$ 步恰为 $\gamma$ 的次数的期望为 $I_\beta(\gamma)$。以下所有 $\gamma$ 都允许自交和重复边。

## 精确密度

对 $r$，把每点先验改为 $N+2r_z$ 分量球面，仍只用前 $N$ 个坐标相互作用，写 $\nu_\beta^{[r]}$ 为对原齐向纯态作此有限改动的态。具体地，取覆盖改动点的有限窗，将更新前后的窗内配分比乘在外部边缘上再归一化，然后在窗内按新核取样。配分比有正上下界，且仅依赖有限个邻点。此定义与取窗无关，也等于先在正场环面改动再按原顺序取极限。令
$$
 L_x^A=\sum_{i\sim x}s_i^A,\qquad
 B_\beta(\gamma)=\beta^2\nu_\beta^{[v]}
               (L_x^X L_y^X-L_x^Y L_y^Y).
$$
则对 $l\ge1$，
$$
 \boxed{\quad I_\beta(\gamma)=w_\beta(\gamma) B_\beta(\gamma),
        \qquad 0\le B_\beta(\gamma)\le72\beta^2.\quad}                \tag{1}
$$
特别，对每个长度，全部前缀的总质量恰为 $6\beta b$，其中 $b=\nu_\beta(X_0X_{e_1}-Y_0Y_{e_1})$。在无磁化点 $B_\beta$ 逐路为零。

**证明。** 先在带纵场 $h$ 的偶周期图上计开链有向访问，只取接下来可以连续走满 $l$ 个普通副本而不遇场腿的情形。删除该段，把两端原来与所删边配对的剩余半边分别接到新增的两个 $X$ 标签上。它们必须分别通到场腿。逆操作在这种图中接回有向路即可。选择各边所用的有序副本消去相应的阶乘。与插入两标签后的剩余图相比，少掉的配对数是 $t_z=v_z-\mathbf1_{z=x}-\mathbf1_{z=y}$，即严格内部时刻的访问数。即使 $x=y$，两个标号也按行进方向区分。

把两标签彼此相连的部分改染成 $Y$，得到的权恰为横向二点的未归一化分子。用 $D_N(n+t)=D_N(t)D_{N+2t}(n)$，在有限图上由此得到
$$
 I_{\beta,h,n}(\gamma)
  =\beta^l d_{\beta,h,n}(t)
          \langle X_xX_y-Y_xY_y\rangle^{[t]}_{\beta,h,n}.            \tag{2}
$$
这里总度数含场腿，$d_{\beta,h,n}(t)$ 也等于改维配分比乘 $\prod_z D_N(t_z)^{-1}$。

对单位球面概率有升维公式
$$
 \int s^A f(s)\,d\sigma_D
     =\frac1D\int \partial_A f(s)\,d\sigma_{D+2},
$$
右边仍只用前 $D$ 维。由球面幂矩逐项验证即得，也适用于这里的指数权。向 (2) 的未归一化分子两端各用一次，$x=y$ 时第二次作用在剩下的同点标签上产生的常数两色相消，$x\sim y$ 时直连边的二次导数项也相消。其余项给
$$
 (\beta L_x^X+h)(\beta L_y^X+h)-\beta^2 L_x^Y L_y^Y.
$$
同时 $t$ 升为 $v$，两个升维分母正好并入 $d_{\beta,h,n}(v)$。撤场时有限段的开标记计数由局部收敛和一致可积收敛到所求次数，因为开标记恰为无限路径。得到 (1)。非负性来自计数，上界来自邻点数。总质量用[访问密度式 (1)](infinite.md)。

## 哪些游走传递无限访问

有序时，以原点全部无限访问的两个方向作计数并归一化，得概率 $\Pi_\beta$。它对沿路径前进一步并平移到新根不变，因为每个有向访问恰有一个前驱和后继。由 (1)，在任意前缀满足 $B_\beta(\gamma)>0$ 时，下一步概率为
$$
 \Pi_\beta(x_{l+1}=z\mid\gamma)
   =\beta\,\frac{d_\beta(v+\delta_z)}{d_\beta(v)}
                 \frac{B_\beta(\gamma z)}{B_\beta(\gamma)},
        \quad z\sim y .                                            \tag{3}
$$
归一性等价于 $I_\beta(\gamma)=\sum_{z\sim y}I_\beta(\gamma z)$。第一项度数比就是按记录 $v$ 乘权后 $(N+2n_z+2v_z)^{-1}$ 的期望。最后一项保留了两端与无穷远的相关，不能只归一化第一项就当成真正的一步律。

由 (1)，在 $\Pi_\beta$ 下几乎必然
$$
 \lim_{l\to\infty} l^{-1}\log B_\beta(\gamma_l)=0 .                  \tag{4}
$$
事实上对每个 $\epsilon>0$，$B_\beta\le e^{-\epsilon l}$ 的前缀概率至多
$C_\beta e^{-\epsilon l}\sum_{|\gamma|=l}w_\beta(\gamma)\le C_\beta(1+l)^3e^{-\epsilon l}$，最后按可达终点使用[横向核式 (1)](return.md)。用 Borel–Cantelli 和常数上界即可。

## 不同温度的典型无限路径

取有序的 $\alpha$ 及任意 $\beta\ne\alpha$，令 $\gamma_l$ 为 $\Pi_\alpha$ 的长度 $l$ 前缀。存在 $c>0$ 使
$$
 \boxed{\qquad
 \limsup_{l\to\infty}\frac1l\log
 \frac{w_\beta(\gamma_l)}{w_\alpha(\gamma_l)}\le -c
       \quad\Pi_\alpha\text{ 几乎必然} .\qquad}                      \tag{5}
$$
由 (1) 和[长游走分离](overlap.md)式 (1)，
$$
 \mathbb E_{\Pi_\alpha}\sqrt{\frac{w_\beta(\gamma_l)}{w_\alpha(\gamma_l)}}
 \le\frac{72\alpha^2}{6\alpha b(\alpha)}
       \sum_{|\gamma|=l}\sqrt{w_\alpha(\gamma)w_\beta(\gamma)}
 \le C_{\alpha,\beta} e^{-c l}.
$$
Markov 不等式及 Borel–Cantelli 得 (5)。若 $\beta$ 也有序，由 (4) 及 $B_\beta$ 上界，(5) 中的权比还可以换成两份前缀概率比，约定 $\log0=-\infty$。交换两温度可知两份无限有向路径律互相奇异，有限长度的亲和度也指数下降。

即便两个温度都处于有序区，在同一无限路径上保持温度改变前后的权相当也不可能。Q1 所需的是新温度的前缀总质量仍为正，式 (5) 本身没有回答这个问题。
