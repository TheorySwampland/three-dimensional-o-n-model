# 假如存在可和的重入点则其磁化率严格高于三次幂

研究推导，待复核。采用[共同窗口](half.md)的模型和记号
$$
      b_N=NG_0-\sigma,\quad d=b_N-\beta,\quad z=\beta m_*^2,\quad
      T=(4\pi d_+/N)^2,\quad \eta=10^{-13},\quad Y=N^{-1/2-\eta}.
$$
在 $|d|\le N^{-2/5}$，充分大的 $N$ 有
$$
  \boxed{\begin{aligned}
       |z-(-d)_+|+\|\beta(g-m_*^2)-N U_T+J\|_\infty
              &\le C\left(Y+\big((-d)_+Y^2\big)^{1/3}\right),\\
       |N\tau-4\pi d_+|+|N/\sqrt{G_0\chi}-4\pi d_+|
              &\le C Y .
  \end{aligned}}                                                      \tag{1}
$$
因此对所有 $\beta\ge\beta_*$ 都有
$$
   \boxed{\qquad
           \chi\ge cN^{3+2\eta},\qquad \tau\le C N^{-3/2-\eta}.
   \qquad}                                                          \tag{2}
$$
这里 $\chi$ 是零场偶周期极限的全格点积和，$\tau$ 是轴上指数率，取 $1/\infty=0$。此外，任取 $t=t_N$ 满足 $Y\ll t\le C$，这里 $\ll$ 表示比值趋零，在 $b_N+t$ 有 $\beta m_*^2\sim t$，在 $b_N-t$ 有
$$
              \chi\sim N^2/(G_0(4\pi t)^2),\qquad \tau\sim4\pi t/N .
$$
这些界不排除任何一个固定分量数下的重入。

## 零磁化点

取[两相内的远端比较 (1)](nearby.md)的 $\mu,e,L,\Gamma=f_L*g$，令
$$
   t=(\mu+2e)/\beta,\quad s_\pm=(\mu\pm e)/\beta,\quad
   w=\sqrt N/L=N^{-1/2-10^{-12}}.
$$
此处 $t>0,\ t\lesssim_\circ N^{-14/5}$。对 $E=\beta(\mathcal L+t)g-N\mathbf1_0-F$，按[三个环带](beyond.md#证明)，
$$
    \|U_t*E\|_\infty\lesssim_\circ
      N^{-0.501}+N^{0.501}N^{-9/5}+e/\sqrt t+N^{-14}/t
                            \lesssim_\circ w .
$$

第二项为半径 $N^{0.501}$ 内的 $\beta t\,g$ 贡献，在外区用 $(\beta\mathcal L+\mu)g$ 的界。[逆格林计算](bulk.md#无零频原子)于是给
$$
       \|\beta g-N U_t+J\|_\infty+|N\sqrt t-4\pi d|
                              \lesssim_\circ w .
$$
$\sqrt t$ 换成 $\sqrt{(s_\pm)_+}$ 的代价至多 $C\sqrt{e/\beta}$。第一行的 $t$ 可换成 $T$，给出 (1) 的零磁化部分。

比较 $\Gamma$ 与 $B_s=f_L*U_s,\ s=s_\pm\ge0$。两者卷积权相同，均为正，外区 $B_s$ 满足齐次方程。因 $s L^2=o(1)$，$B_s\asymp 1/L$ 在半径 $3L$ 的比较环带成立。由[内盒差计算](eighth.md#两侧都作相同平均)，
$$
 \begin{aligned}
        |\Gamma-B_s/b|/(B_s/b)&\lesssim_\circ (L w+1)/N
                          \qquad(\text{比较环带}),\\
        \sum_{Q_{3L}}|\Gamma-B_s/b|&\lesssim_\circ (L^3 w+L^2)/N.
 \end{aligned}
$$
第一项为 $O_\circ(N^{-1/2})$，第二项乘 $s$ 为 $O_\circ(N^{-6/5})$ 以内。故外区比较在 $s=s_+$ 给 $\chi$ 以 $(1-O_\circ(N^{-1/2}))/(bs)$ 的下界，$s=0$ 时理解为无穷。在 $s=s_->0$ 时得相应的上界。这里 $\Gamma$ 和 $g$ 的和相同，外区一致可比，故指数率也可用同一比较。由于 $N\sqrt s\lesssim_\circ N^{-2/5}$，相对误差贡献 $O_\circ(N^{-9/10})$ 足够。若 $s_-\le0$，两个倒数的下界用零。结合轴向率 $\operatorname{arcosh}(1+s/2)$ 即证第二行。

## 有序点与推论

有序点用 $|\mu|\le e$。取 $y=w+(z w^2)^{1/3},\ t=(y/N)^2$，按[留下零频原子](bulk.md#留下零频原子)计算，仍把内部拆为前述三个环带，得到
$$
    |z+d|+\|\beta(g-m_*^2)-N U+J\|_\infty
       \lesssim_\circ N^{-0.501}+y+w^2/y+z w^2/y^2
       \lesssim_\circ y .
$$
因 $z\ge0$，用带小常数的 Young 不等式吸收 $z^{1/3}$，得到 $z\lesssim_\circ (-d)_++w$。代回可将 $y$ 换成 $w+((-d)_+w^2)^{1/3}$。当 $d\ge0$ 时这还给 $d_+\lesssim_\circ w$，故可用 $U_T$ 且第二行成立。取各处损失的总指数小于 $10^{-12}-\eta$，得 (1)。

已知[所有候选相界](beyond.md)满足 $|d|\le C Y$。结合有序集开且含足够大逆温度后的整条射线，$\beta\ge\beta_*$ 的零磁化点都在 (1) 内并满足 $|d|\le C Y$，从而得到 (2)。最后的等价式在 $t\le N^{-2/5}$ 用 (1)，在较大 $t$ 用[旧的两侧比较 (3)](half.md)。
