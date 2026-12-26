# 好尺度二点的有限快度展开及大动量权

**研究推导，待复核。** 全格零场最近邻 XY，$R\to\infty$。给定小常数 $\rho>0$，若
$$
                      Rm_{\rm ax}(b_R)\le R^{-3\rho},               \tag{1}
$$
可在 $R^{1+\rho}\le S\le R^{1+2\rho}$ 选偶整数尺度满足[复磁矩 (1)](strand.md)，同时有
$$
       g(S)\ge c S^{-d_0},\qquad
                  g(h)/g(S)\le C\max(1,S/h)^{d_0}\quad(h\ge1).      \tag{2}
$$
此处 $g$ 为当温轴向二点，$d_0$ 可随 $\rho$ 增大。只读 $t,y$ 平面、以 $g(S)$ 归一的水平单磁二点。在一条子列上，
$$
              \frac{G_{b_R}(S t,0,S y)}{g(S)}
                   \longrightarrow G(t,y)
                =\int e^{-tE+i y p}\,d\nu(E,p),\qquad t>0,           \tag{3}
$$
取最近格点，对该域的紧集一致。极限谱为正、支在 $E\ge|p|$。令
$$
                    d\lambda(p)=\int e^{-E}\,d\nu(E,p),
         \qquad     d\omega(p)=e^{|p|}d\lambda(p) .
$$
$\lambda$ 是对称概率测度。每个固定 $0<a<b$，有某个有限 $C$ 使
$$
           \omega([-u,u])\le C(1+u)^C,\qquad
                    \omega([a u,b u])\ge c_{a,b} u^{-C}
                                      \quad(u\text{ 充分大}).       \tag{4}
$$
无需预设连续旋转不变性。结论在一条放大的辅助尺度上，用于恢复原尺度的运动窗。

## 选尺度

在 (1) 下，最后 $b_R\ge\beta_\chi/2$，由[真实质量的反演](../mass/inversion.md)。对任一 $h\le R^{1+3\rho}$ 用单调性降至质量 $1/h$ 的温度，得 $g(h)\ge c h^{-2}$，见[轴点下界](../mass/annulus.md#下限和可用的上界)；有限小 $h$ 调整常数。在 $2\le h\le R^{1+2\rho}$ 的二幂中最大化 $h^{d_0}g(h)$，$d_0$ 取到
$$
                        (d_0-2)(1+2\rho)>d_0(1+\rho).
$$
末端二幂的值超过 $h<R^{1+\rho}$ 的全部上界。如此取 $S$，轴向不增给 (2)。

## 有正时间的极限

把单点磁谱在所取时间轴的能量和 $y$ 动量乘 $S$，除以 $g(S)$，记为 $\nu_S$。由 (2) 对每个固定 $t>0$ 有
$$
                  \int e^{-tE}d\nu_S\le C\max(1,t^{-d_0})
$$
对充分大 $S$ 成立。按[原格低能锥](cone.md)，在固定物理能带动量也有界。取子列后，正时间 Laplace 积分收敛且局部一致，给 (3) 和谱锥，$G(1,0)=1$。由[两半径预测](../../../ising-to-o-n/work/continuity/prediction.md#逐点的尺度比较)，$G(t,0)\le C/t$ 于 $t\ge1$，故 $\nu$ 无零能量原子。谱增长满足 $\nu\{E\le u\}\le C(1+u)^{d_0}$。按 $E\le 2u+2$ 及其余两部分积分，立刻给 (4) 的上界。

## 不先用旋转等变

对每个 $r>0$，令
$$
          F_r(\zeta)=\int
                  e^{-r(E\cosh\zeta-p\sinh\zeta)}\,d\nu
                \qquad (|\Im\zeta|<\pi/2).
$$
$F_r$ 延拓为整函数，周期 $i\pi/2$。确实在以 $i j\pi/2$ 为心的各水平带用 $F_r(\zeta-i j\pi/2)$。在两张带重叠的纯虚轴开段，这都是同一实平面上的极限二点，因 $t,y$ 的格轴可作四分之一旋转，取整误差由正时间和谱锥吸收。恒等定理给整张交域的相合。以离虚部最近的角度取图，
$$
        |F_r(\zeta)|\le
          \int \exp[-2^{-1/2}r e^{-|\Re\zeta|} E]\,d\nu
                        \le C_r e^{d_0 |\Re\zeta|}.
$$
故 $F_r$ 是 $e^{4\zeta}$ 的有限 Laurent 多项式，次数的绝对值至多 $J=\lfloor d_0/4\rfloor$，由零和无穷处的增长即可。这里没有丢掉非恒定系数。

记
$$
            B_s(E,p)=(E\cosh s+p\sinh s,\ p\cosh s+E\sinh s)
                          \qquad(s\in\mathbb R).
$$
对每个 $t>|v|$，取 $(t,v)=r(\cosh a,\sinh a)$，则
$$
          \int e^{-tE+v p}\,d((B_s)_*\nu)=F_r(a-s).
$$
选 $2J+1$ 个不同实数 $s_j$，按 Laurent 插值，此积分对任意 $s$ 都等于这些固定 $s_j$ 所得值的一个线性组合，系数只依赖 $s,s_j$。由 Laplace 变换唯一性，对应测度本身满足同一关系。具体先在 $t>|v|$ 的复管延拓，取实部 $(1,0)$ 后用有限测度 Fourier 唯一性。因此任意有界 Borel 集 $A$ 的 $\nu(B_s A)$ 是 $e^{4s}$ 的有限 Laurent 多项式。

## 正能量沿一根轴的放大

由 $p$ 对称及无零能量原子，存在有界 $A$ 使 $\nu(A)>0$ 且 $0<c_1\le (E+p)/2\le c_2$ 于 $A$，其中 $c_2/c_1$ 可小于给定 $b/a$。取固定 $d$ 使 $[d c_1,d c_2]\subset(a,b)$，令 $e^s=d u$。在 $B_s A$ 上有
$$
                    p\in[a u,b u],\qquad E-p=O(u^{-1})
$$
于充分大的 $u$。非负 Laurent 多项式 $\nu(B_s A)$ 在 $s=0$ 非零，所以在 $s$ 大时至少 $c e^{-4J s}$。将 $e^{p-E}$ 积分在此集合即得 (4)。这个证明只用频谱在固定集合沿快度方向的有限维展开，不要求单粒子原子。
