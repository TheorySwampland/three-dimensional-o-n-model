# 临界点两侧的正场二荷与磁化区间

**研究推导，待复核。** 仍取三维自由 XY，记 $d=|b-\beta_\chi|$，$b$ 是逆温度，$m=M_b(h)$ 是齐次非负场下的磁化，$h=0$ 处取 $h\downarrow0$ 的右极限。$b$ 可以大于 $\beta_\chi$。下面不需认定有序阈值，也不先假设全格距极限。

## 二荷

存在固定 $c,\eta>0$，在 $d+m$ 充分小时有
$$
 \boxed{\qquad
     0\le\langle \cos(\theta_x+\theta_y)\rangle_{b,h}
              \le C m^2 (d+m)^\eta
                      \qquad(|x-y|_\infty\le(d+m)^{-c}).
 \qquad}                                                          \tag{1}
$$
由[两参数比较](uniform.md)只需处理 $b>\beta_\chi$。在大盒 $Q_L$ 外全固定为第一轴正向，记中心磁化为 $W_L(b)$。临界时有[幂上界](../../large-charge/pinnedcharge.md#两个直接推论与限制) $W_L(\beta_\chi)\le C L^{-w}$，缩小 $w$ 使 $0<w<1$。取 $q=d+m$，$L=\lfloor q^{-1/5}\rfloor$。上调盒内和贴边耦合时，每个磁化导数的绝对值至多二，因此
$$
   \max_{Q_{\lfloor L/2\rfloor}} \langle X_i\rangle^+_{Q_L,b}
                    \le W_{\lfloor L/2\rfloor}(\beta_\chi)+C d L^3
                    \le C L^{-w}.
$$
在 $L^{c_0w/6}\le s\le L^{w/6}$ 内取一枚[普通增长纪录](../drift/record.md#全部前缀)，$c_0>0$ 固定。写 $A_s=X_s/s^3\gtrsim s^{-2}$，$X_s$ 用临界值。令 $f$ 是 $Q_s\setminus\{0\}$ 的均匀概率，$F=\sum f_i z_i^2$。

在任意自由盒中，$|F|^p$ 对偶整数 $p$ 展开为非负系数的中性矩之和。故零场下先增边，令 $Q_L$ 外全部接到共同自由点，送接线强度到无穷，再转到正固定边界。由[正场标签分解 (3)](source.md#把二荷窗的矩带入正场)，
$$
    \|F\|_{p,b,0}
        \le \|F\|_{p,Q_L,b,0}+C L^{-w}
        \le e^{C d L^3/p}\|F\|_{p,Q_L,\beta_\chi,0}+ C L^{-w}
        \le C_p A_s s^{-\gamma}.
$$
第二步用同一自由盒中两个 Gibbs 密度之比。末步用[二荷矩 (5)](cycle.md#三维临界尺度)，$\gamma>0$ 不依赖 $p$。即使大自由盒尚未覆盖 $Q_L$，先增大到覆盖即可。

如此在[换色后保留真场腿 (2)](uniform.md#换色以后仍有一枚真场腿)中，$m+\sigma\le C_p A_s s^{-\gamma}$ 仍成立。二点下界因 $b\ge\beta_\chi$ 而直接从临界继承。其余证明逐行相同，先选充分大的固定 $p$，得到同点幂降，再由 $C\odot M$ 半正定及临界 $G(x,y)\gtrsim(1+|x-y|)^{-2}$ 得 (1)。最后以右极限取得零场正分支。

## 以临界磁化为单位

写 $M=M_{\beta_\chi}(h)$。由[严格等温线 (1)](thermal.md#结论)及 (1)，可取同一个 $\eta>0$ 使 $h\lesssim M^{3+\eta}$。有固定 $c_1>0$ 使
$$
 \boxed{\qquad
    |M_b(h)-M|\le C d M^{2+\eta}/h\le M/2
            \qquad\left(d\le c_1 h/M^{1+\eta},\quad 0<h\ll1\right).
 \qquad}                                                         \tag{2}
$$
这里 $d\le C c_1 M^2$。只要沿增边方向仍有 $M_b(h)\le 2M$，由[逐边相位平方](../../large-charge/harmonic.md#保留有限频率的正场温度窗口)及 (1)，立得第一不等式，再取 $c_1$ 足够小。固定正场下的温度连续性也可直接用同一相位平方中同号项至多一得到，故不会先到达 $2M$。减边方向更直接。

例如有临界上界 $M(h)\lesssim h^\zeta$，$0<\zeta<1/(1+\eta)$，则
$$
     M_{\beta_\chi+d}(0+)
              \lesssim d^{\zeta/[1-(1+\eta)\zeta]} .
$$
确实 $c_1 h/M(h)^{1+\eta}$ 连续，趋于零，可令它等于 $d$。在 (2) 及原上界中代入即可。临界幂上界已有某个无条件的 $\zeta>0$。

## 真二荷给出的尺度

另假设[非零全格距极限](../normalization.md)，写 $\Delta,D_2$ 为普通磁维数和[二荷维数](../pole/exponent.md)。若有 $W_R(\beta_\chi)\lesssim R^{-w_*}$，则
$$
   \boxed{\begin{aligned}
      \liminf_{d\downarrow0}
             \frac{\log \chi_0(\beta_\chi-d)}{\log(1/d)}
                           &\ge \frac{3-2\Delta}{3-D_2},\\
      \liminf_{d\downarrow0}
           \frac{-\log M_{\beta_\chi+d}(0+)}{\log(1/d)}
                           &\ge \frac{w_*}{3-D_2}.
   \end{aligned}}                                                  \tag{3}
$$
第二行允许 $-\log0=+\infty$。若固定端柱的曲率至多为任意小正幂，[正边界比较](../charge/soft.md#一臂与软场)允许在结论中取 $w_*=\Delta$。

证明时给定任意 $\lambda>0$，取 $R=\lfloor d^{-1/(3-D_2+\lambda)}\rfloor$。由[二荷尺度上的双向扰动 (4)](occupation.md#逼近二荷单位的指数矩)，$Q_R$ 的内部普通边统一减弱 $d$，保留临界自由盒的全部多项式下界的普通二点至相对 $o(1)$。在固定小比例的内盒上，此类下界由[触面镜像 (2)](../drift/image.md#不损失的方向)得到。具体地，在半径 $aR$ 内原二点至少 $g(\lceil 3aR\rceil)$，离盒触面总损失至多 $C g(R)$，取 $a>0$ 充分小即可。因此 $\chi_0(\beta_\chi-d)\gtrsim R^3g(R)$。

对增边方向，同一扰动界保留正固定边界中心磁化。这里贴固定标签的边也要增强，先仅改内部，再用正场磁化的次可加性和横向核单调性得到 $m((1+t)h)\le (1+t)m(h)$，令 $t=d/\beta_\chi$。由正边界支配，$M_{\beta_\chi+d}(0+)\le W_R(\beta_\chi+d)\le(1+o(1))W_R(\beta_\chi)$。令 $\lambda\downarrow0$ 即为 (3)。
