# 固定圆环窗复零点的内缘正好是物理磁质量

**条件定理，研究推导待复核。** 取[固定圆环窗](vortex.md)的全格真空连续流极限 $X$，$\beta_\chi/2\le b_R\le\beta_\chi$，假设统一临界标准柱上界。设 $\mu=\lim Rm_{\rm ax}(b_R)<\infty$。以一枚固定实光滑圆环窗 $F=u(r,z)e_\theta$ 归一 $\|u\|_\infty=1$，令
$$
        M_L(w)=\mathbb E \exp(w X(F(\cdot/L))),\qquad
        R_L=\inf\{|w|:M_L(w)=0\}.
$$
这些函数整且偶，实轴与虚轴上都没有零点，见[单窗复零点](order.md)。则
$$
    \boxed{\qquad
                \lim_{L\to\infty}R_L=\mu .
           \qquad}                                                   \tag{1}
$$
$R_L$ 也是零点处对数矩生成函数的 Taylor 收敛半径，故
$$
     \mu=\lim_{L\to\infty}\left(\limsup_{j\to\infty}
              \left|\frac{\kappa_{2j}(X(F(\cdot/L)))}{(2j)!}\right|^{1/(2j)}
                                        \right)^{-1}.
$$
须先在每个 $L$ 上取高阶极限。若 $\mu>0$，取最近零点的任一列，其所有聚点都在 $\{-\mu,\mu\}$。若 $\mu=0$，更有 $R_L\asymp L^{-1}$。

## 正质量的内缘计数

设 $\mu>0$，$n_L(r)$ 是 $|w-\mu|\le r$ 内的零点数，计重数。记
$$
  p(t)=\lim_{L\to\infty}L^{-3}\log M_L(\mu+t)
              =\int G((\mu+t)u)\,d\nu,\qquad
                     d\nu=2\pi r'\,dr'\,dz .
$$
$G=\mathcal G_X$ 是全格化学势压强曲线。由[圆环压强](vortex.md)，$p(0)=0$，$p(t)>0$ 对所有 $t>0$。对充分小的 $r>0$，
$$
 \boxed{\quad
   0<\liminf_{L\to\infty} L^{-3} n_L(r)
       \le\limsup_{L\to\infty} L^{-3} n_L(r)
       \le C p(2r).
       \quad}                                                        \tag{2}
$$
若选平顶窗使 $\nu\{|u|=1\}>0$，还有定量下界
$$
      \liminf_{L\to\infty} L^{-3} n_L(r)
              \ge\frac{c r^3}
                      {\log^5(1/r)(1+\log\log(1/r))}.                \tag{3}
$$
若另有 $p(t)\asymp t^\alpha$ 于小正 $t$，则 (2) 中两个极限界均与 $r^\alpha$ 可比，不需要 (3) 的对数损失。未证明一般情况下这些计数的归一极限存在。

上界在中心 $\mu$ 的半径 $2r$ 圆上用 Jensen 公式。模不超过 $M_L(\mu+2r)$，中心值至少一。为证下界，记 $u_L(w)=L^{-3}\log|M_L(w)|$。由[磁隙管域 (1)](tube.md)，在 $|\Re w|<\mu$ 的任一紧集上，充分大的 $L$ 无根，且 $u_L$ 及其各固定阶导数趋于零。取
$$
             a=\mu-r/8,\qquad b=\mu+\delta r,\qquad
                       0<\delta\le1/64 .
$$
固定 $r$，在以 $a$ 为中心的半径 $d_L\in[r/2,5r/8]$ 的盘中消去零点，选边界无根。以 $v=w-a$ 为局部变量，盘内每个零点写成 $a+\zeta$。置
$$
 h_L(a+v)=u_L(a+v)-L^{-3}\sum_\zeta
                      \log\left|\frac{d_L(v-\zeta)}
                                            {d_L^2-\bar\zeta v}\right|.
$$
它调和，且 $u_L\le h_L\le L^{-3}\log M_L(\mu+r)$，$h_L(a)\ge0$。最后一式因 $M_L(a)\ge1$。所消去的零点全计入 $n_L(r)$。对固定 $r$ 它们满足
$$
                      |\zeta|\ge(r/8)(1-o_L(1)),
$$
因为每个严格小于 $r/8$ 的中心闭盘都在无零管域内。故每个被减去的项在 $v=0$ 绝对值至多固定常数。

取任意固定 $N\ge1$。$h_L$ 在实点 $a$ 到 $b$ 的 $N$ 次 Taylor 余项至多
$$
                  C\,2^{-N} L^{-3}\log M_L(\mu+r).
$$
确实对调和上界减去 $h_L$ 的非负调和函数，圆周上各 Fourier 系数模至多为其中心值，因此在 $|v|/d_L\le1/3$ 的幂级数尾有此界。$u_L$ 的固定阶 Taylor 系数趋零。对每个消去项，用 $\log(1-v/\zeta)$ 与 $\log(1-\bar\zeta v/d_L^2)$ 的实部计算前 $N$ 阶系数。即使 $b$ 落在这些级数的收敛半径外，有限项的绝对值和仍至多
$$
            C+\sum_{j=1}^N
                  \frac{(1+8\delta+o_L(1))^j+(1/3)^j}{j}.
$$
只对 $h_L$ 使用余项估计。由 $u_L(b)\le h_L(b)$，沿实现计数下极限的子列送 $L$，得到
$$
    p(\delta r)
       \le C\left(1+\sum_{j=1}^N\frac{(1+8\delta)^j}j\right)
                           \liminf_L L^{-3} n_L(r)
                             + C2^{-N}p(r).                         \tag{4}
$$
取 $\delta$ 固定再取 $N$ 大，得 (2) 的严格性。若 $p(t)\asymp t^\alpha$，同一 $N$ 可在小 $r$ 统一选取，给出所称精度。

对平顶窗，由[零区外的统一下界](../thermal/chemical.md#零区外的统一下界)和凸性，$p(t)\ge c t^3/\log^2(1/t)$，$p(t)\le C t$。取 $N=\lceil 8\log_2(1/r)\rceil$、$\delta=1/(64N)$，(4) 最后一项可吸收，有限和为 $O(1+\log N)$。得 (3)。由实系数，对称的两个半盘各正好取得一半计数。负阈值由偶性相同。

## 距原点最近的零点

正质量时，管域给 $R_L\ge\mu-o(1)$，(2) 给反向上界，并排除最近零点在实阈值以外的任何聚点。零质量时，对每个固定 $L$，$Y_L(B)=L^{-1}X(B(\cdot/L))$ 仍是同一温度列在另一固定单位上的连续真空流极限，物理质量仍为零。故[三次零点计数 (1)](order.md#复零点)以同一常数适用于所有 $Y_L(F)$，在某个统一有界的圆盘中必有零点。另一方面[一致局部指数矩](torus.md#一个二阶输入)使其矩生成函数在某个固定原点圆盘内离一小于 $1/2$。因此 $R_L\asymp L^{-1}$，完成 (1)。零质量结论对任何非梯度光滑紧支窗都成立，无需圆环形状。
