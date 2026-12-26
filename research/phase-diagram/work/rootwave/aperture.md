# 小窗平均的偏移谱上界与正交块平方

研究推导，待复核。三维最近邻单位球面，固定有限 $N\ge3$ 和有序逆温。$m=m_*(\beta),\ \rho=\rho_*(\beta),\ A=m^2/\rho,\ \lambda=m/\rho$。给 $X,Y$ 平面沿第一格轴实化学势 $\mu$，加同面实场 $hX$。取
$$
           h=r^2,\qquad |\mu|\le r^{1-10^{-6}},\qquad u=\mu/r .
$$
记 $U$ 为一根平面外轴，$F_{\mu,h}(x)=\langle U_0 U_x\rangle_{\mu,h}$，先取体极限。记 $B$ 为边长 $\ell\asymp r^{-0.999}$ 的立方块，$T_h=F_{0,h}$。有
$$
 \boxed{\qquad
       \langle|\bar U_B|^2\rangle_{\mu,h}
          \le \frac{c_\Box A}{\ell}
                - \frac{A}{4\pi}\sqrt{\lambda h+\mu^2}
                +O(r^{1.0005}).
       \qquad}                                                      \tag{1}
$$
这里 $\bar U_B$ 为块内平均，$c_\Box$ 用[普通零场块均值](../thermal/bias.md#结论)的常数。相同的普通横向量在 $\mu=0$ 有等式至同一精度。整数格频率用 $[-\pi,\pi]^3$，积分均除以相应维数的 $(2\pi)^j$。

## 两个偏移和两种谱上界

令 $\eta$ 是不超过 $r^{0.02}$ 的最大 $4$ 的整数幂，$w=\mu/\sqrt\eta$。则 $|w|\le 2r^{0.989999}$。记 $\Lambda_v$ 为偏移 $v$、实场 $h$ 时的平面外记录边缘。由[记录熵 (2)](band.md#每个大块只付很小的熵)和[倍增余项 (1)](dyad.md#结论)，
$$
 \begin{aligned}
      D(v,h)&=\mathcal P(v,h)-\mathcal P(0,h)-\tfrac12\rho v^2,\\
      0\le D(w,h),\,D(2w,h)&\le C r^{2.969},\qquad
      \limsup_{V\to\infty}V^{-1}\mathsf D(\Lambda_w\Vert\Lambda_0)
                                             \le C r^{2.969}.       \tag{2}
 \end{aligned}
$$
例如把所引结论中 $q$ 取 $3-10^{-5}$。由[正谱的第一次逆矩](ledger.md#结论)、[剩余轴谱隙和端点](loaded.md#一份正谱和两份导数)有
$$
        0\le h\widehat F_{v,h}(k)\le1,\qquad
            0\le v^2\widehat F_{v,h}(k)\le C
                                  \quad(v=\mu,w).
                                                                    \tag{3}
$$
第一式也用到 $F$ 逐点非负和 $h\sum_x e^{v x_1} F_{v,h}(x)=M(v,h)\le1$，因层和对称。第二式用时间谱的 $E\ge |v|$。并且 $\widehat F_{v,h}(k_1,k')\le \widehat F_{v,h}(0,k')$。

下面用[时间频带](band.md)的论证得到定量的窄横频平均。取二次幂 $L\asymp r^{-1.005}$，在边长 $L$ 的横向方块内取
$$
       a_L(y)=L^{-1} a(y/L)
$$
用固定光滑实函数 $a$，紧支于单位方块内部、二范数为一，再归一到离散二范数一。对任意横格频 $|q'|\le 2r^{0.98}$，
$$
       \boxed{\quad
           \int |\widehat a_L(k'-q')|^2
                          w^2\widehat F_{w,h}(0,k')\,\frac{d^2k'}{(2\pi)^2}
                       \le A+C r^{0.01}.
           \quad}                                                   \tag{4}
$$
$\widehat a_L$ 是不带体积因子的离散 Fourier 和。这里不对未平均的零横频值使用相同上界。

## 时间频带的精度

取 $J=\lfloor r^{-0.09}\rfloor$，沿用[零和测试](band.md#一组零和测试)，把该文 $a_r$ 换成 $a_L(y)e^{\mathrm i q'\cdot y}$。具体取二范数一的固定光滑实包络 $b$ 紧支于 $(0,1)$，置
$$
       b_j(t)=L^{-1/2}b(t/L)e^{2\pi\mathrm i jt/L},\qquad
       Z_j=\sum_{t,y}(\nabla_1 b_j)(t) a_L(y)
                         e^{\mathrm i q'\cdot y} U_{t,y},\qquad
       B_0=\sum_{J\le j<2J}|Z_j|^2 .
$$
按块镜射铺开，和记为 $B_{\rm all}$。熵变分及普通场配分的三轴压缩如该文 (4)，用 (2) 得
$$
     s\,\mathbb E_{\Lambda_w} B_0
          \le C r^{-0.046}+\tfrac18\log\mathbb E_{2L,h} e^{s B_{\rm all}} .
                                                                    \tag{5}
$$
左边先送体极限，右侧的指数矩仅在普通 $2L$ 环面读取。$L^3 r^{2.969}\le C r^{-0.046}$，且 $L\sqrt h\asymp r^{-0.005}$，普通有场的对数配分减体积乘体压强比任意固定幂小，见[有场热迹的加倍](../../../ising-to-o-n/work/uniform-phase-diagram/ordered/thermal.md#二从远端到有场压强)。

把八块内实虚部分开得实向量 $Z$，记 $K$ 为普通 $2L$ 盒上的协方差矩阵。与[频带指数矩 (5)](band.md#普通图的频带指数矩)一样，
$$
        \mathbb E_{2L,h}e^{v\cdot Z}\le e^{C|v|^2},\qquad
                        \operatorname{Tr}K\le 8J(A+C r^{0.02}).
$$
前者只用时间差分和周期高斯支配。后者对每一项使用 $\Omega(k_1)\widehat T_{2L,h}(k)$，$\Omega(t)=4\sin^2(t/2)$。离开
$$
           |L k_1-2\pi j|+L|k'-q'|\le \sqrt J
$$
的 Fourier 能量为 $O_P(J^{-P})$，$P$ 可任取，使用光滑包络的离散分部，镜射只改频率符号。被积量全域有界。在此带上，$|k_1|\asymp r^{0.915}$，$|k|/r\le C r^{-0.085}$。由[有场有限周期比较](../thermal/spectrum.md#从有限周期传到体谱)及[增宽频带 (3)](../thermal/correction.md#一条频率较大的腿)，普通谱为
$$
             h\widehat T_{2L,h}(k)
                =\frac A{\lambda+|k/r|^2}+O(r^{0.9}).
$$
乘 $\Omega(k_1)/h$ 主项至多 $A$，误差足够。测试表的能量为 $1+O_P(L^{-P})$，$P$ 任意固定。

对 $|v|\le r^{-0.06}$，与所引指数矩证明相同，
$$
       \log\mathbb E_{2L,h}e^{v\cdot Z}
                     =\tfrac12 v^{\mathsf T} K v+O(r^{0.2}).
$$
确实四阶余量至多
$$
        C hL^3\left(\frac{r^{-0.06}J^{3/2}}{h L^{5/2}}\right)^4
                      \le C r^{-1.015+4(0.5125-0.06-0.135)} .
$$
取 $s=r^{0.012}$，用标准高斯向量 $G$ 和 $v=\sqrt{2s}G$ 积分，截断外用全域次高斯界。故
$$
       \log\mathbb E_{2L,h} e^{s B_{\rm all}}
              \le 8s J(A+C r^{0.02})+C s^2 J+C r^{0.2}.
$$
代回 (5)，得 $\mathbb E_{\Lambda_w} B_0/J\le A+C r^{0.01}$。对时间谱用[高频降到偏移尺度](band.md#从读到的时间频带降到偏移尺度)，在上述时间带 $\Omega(k_1)\asymp r^{1.83}$，有
$$
     \Omega(k_1)\widehat F_{w,h}(k_1,k')\ge
        (1-Cr^{0.14})\, w^2\widehat F_{w,h}(0,k') .
$$
这只需 $2(\cosh w-1)\ge w^2$ 及 $w^2/\Omega(k_1)\le C r^{0.14}$。体极限的 $|Z_j|^2$ 正是左侧在时间及横向的相应频率平均。用相同包络的尾界，平均各 $j$ 即得 (4)。

## 正交场波分配

记 $k=r p$，并记
$$
       S_v(p)=h\widehat F_{v,h}(rp),\qquad
       a=\frac{\lambda+|p|^2}{\lambda+|p|^2+u^2},\qquad
       D=1-a,\qquad b=a+D/\eta .
$$
对任意 $|p|\le 2r^{-0.02}$，用[正交场波分配 (3)、(4)](yukawa.md#给正交场波分配幅度)，取基准波幅 $v_0=r^{0.1}$，两份为 $a v_0,b v_0$。因 $(1-\eta)a+\eta b=1$，有
$$
           S_\mu(p)\le(1-\eta)a^2 S_0(p)
                            +\eta b^2 S_w(p)+C r^{0.1}.
$$
具体地，零波幅的压强余量至多 $\eta D(w,h)$，这里 $D(w,h)$ 指 (2)。按 $h v_0^2$ 除后可忽略，四阶余量至多 $C v_0^2(1+\eta^{-3})\le C r^{0.14}$。格频用有理逼近，零点由连续性。按 (3) 和 $S_0(p)=A/(\lambda+|p|^2)+O(r^{0.9})$，
$$
 S_\mu(p)\le
       \frac{a^2 A}{\lambda+|p|^2}
       + \frac{u^2}{(\lambda+|p|^2+u^2)^2}
                                 w^2\widehat F_{w,h}(0,rp')
       + C r^{0.02}.                                                \tag{6}
$$
确实 $\eta b^2=\eta a^2+2aD+D^2/\eta$，第一项乘 $S_w$ 至多 $\eta$，第二项由 $S_w\le C\eta/u^2$ 至多 $C\eta/\lambda$。$u=0$ 时直接读原式。

## 积回小块

写 $W_\ell(k)=|\ell^{-3}\sum_{x\in B} e^{\mathrm i k\cdot x}|^2$，取光滑截断 $\chi(r^{0.02}p)$，单位球内为一、半径二外为零、值在零一之间。记 $\Lambda=\sqrt{\lambda+u^2}$。用
$$
        W_\ell(rp)\chi(r^{0.02}p)
$$
乘 (6) 并积分。权的总量至多 $C(r\ell)^{-3}=O(r^{-0.003})$。对第二项先沿 $p_1$ 积分，需作用 (4) 的二维权为
$$
    \Psi(p')=\int W_\ell(rp)\chi(r^{0.02}p)
                          \frac{u^2}{(\Lambda^2+|p|^2)^2}
                                             \,\frac{dp_1}{2\pi}.
$$
$\|\Psi\|_1+\|\nabla\Psi\|_1\le C(1+|u|)$，因 $W_\ell$ 在 $p$ 坐标的梯度至多 $C r\ell$，分式本身的积分为 $C u^2/\Lambda$，梯度也可积。故以 $q'=r p'$ 代入 (4) 后对 $\Psi(p')$ 积分，可把小窗平均换为原读数，代价至多
$$
                   C(1+|u|)/(r L)=O(r^{0.004999}).
$$
这里用了 (3) 中 $w^2\widehat F$ 的全域上界及窗的频率绝对一次矩至多 $C/L$。因此 (6) 右侧第二项中的 $w^2\widehat F$ 可在积分意义下以 $A$ 上估，总误差至多 $O(r^{0.004})$。两项主部正好合成 $A/(\Lambda^2+|p|^2)$。

基本区上删去截断的代价为 $O(r^{0.016})$。事实上 $S_\mu\le1$，且
$$
         W_\ell(rp)\le C\prod_j (1+r\ell |p_j|)^{-2}.
$$
故 $|p|\ge r^{-0.02}$ 的尾积分至多 $C (r\ell)^{-4} r^{0.02}$。回到原格频，块均值平方的上界是
$$
            A\int_{[-\pi,\pi]^3}
                  \frac{W_\ell(k)}{|k|^2+r^2\Lambda^2}\,
                        \frac{d^3 k}{(2\pi)^3}
                            +O(r^{1.004}).
$$
在 $\mu=0$ 时以上积分有双侧误差，由普通谱本身即可。把格块权换为 $W(\ell k)$，$W$ 是连续单位块的平方 Fourier 权，并把积分放大到全空间，代价 $O(\ell^{-3})$，见[连续格块的替换](../thermal/bias.md#只把一个频带传到零场)。三维 Yukawa 核给最后的积分为
$$
              c_\Box/\ell-r\Lambda/(4\pi)
                           +O((r\Lambda)^2\ell).
$$
最后一项由距离至多 $\sqrt3\ell$ 及指数的二阶余量，至多 $O(r^{1.000998})$。这证明 (1)。
