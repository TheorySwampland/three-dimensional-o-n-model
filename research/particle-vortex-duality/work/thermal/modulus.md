# 真实缩放质量的统一连续模

**条件定理，研究推导待复核。** 三维最近邻自由 XY，采用临界标准柱曲率一致有界和[热单标尺度 (1)](block.md)。$T_R=R^3p_R$，$d_0<2$。没有磁尺度条件。写
$$
                 m_R(t)=R\,m_{\rm ax}(\beta_c-t/T_R).
$$
对每个 $L<\infty$，所有充分大 $R$，$0\le t\le t+u\le L$，$0<u\le1$，有
$$
       \boxed{\begin{aligned}
              0&\le m_R(t+u)-m_R(t)
                                \le C_L u^{1/3}\log(e/u),\\
                   m_R(t+u)&\le C_L\big(m_R(t)+u^{1/3}\big).
       \end{aligned}}                                               \tag{1}
$$
因而[升温质量函数](rate.md#同一升温列的真实质量)有相同的模。在任一质量仍为零的剂量处，后一式给无对数的右侧上界。这不证明存在正质量的固定剂量。

## 两个接线端之间的复改动

取[接线证书 (1)](../mass/certificate.md)的 $Q_R$、$\partial Q_{nR}$ 两个端角，$n\ge32$ 为整数，初始所有普通边取真实 $b=\beta_c-t/T_R$。仅在证书的中段 $B_{R,n}$ 内再减 $z/T_R$，两个端部留在原来的 $b$。记以原接线律计算的[局部热配对式](count.md)为
$$
            D_0(z)=Z_1(z),\qquad
            D_1(z)=Z_{\cos(\alpha-\omega)}(z),
$$
其中 $f=-\mathbf1_{B_{R,n}}$，$Q_{\rm near}$ 只减当温全格中距离不超过 $R$ 的配对。固定的 $r>0$ 可取与 $n,t,R$ 无关，使
$$
                  |D_j(z)|\le e^{C n^3 |z|}
                        \quad(|z|\le r,\ j=0,1).                   \tag{2}
$$
每个标号距接线端有 $R$ 间隔，所以[独立胞计数](count.md#固定各胞的阶数)适用。$z$ 为实数时 $D_0>0$，而 $D_1/D_0$ 是局部改温后的端点点积，因两个标量减除完全相同。

置 $m_R(s)=0$ 于 $s<0$，该延拓只用于上界。当 $x$ 为实数且 $|x|\le r$，
$$
 \begin{aligned}
           n^{-1}\log D_1(0)&\ge -m_R(t)-C\log n/n,\\
           n^{-1}\log D_1(x)&\le -m_R(t+x)
                       +C_L\log n/n+C n^2 |x| .                   \tag{3}
 \end{aligned}
$$
第一步是[接线两侧估计](../mass/certificate.md#原格不等式)的下界，只用初始图全在 $b$。第二步在 $t+x\ge0$ 时将两个端部全部补到临界，保留中段实际 $b_R(t+x)$，由 Ginibre 可放大点积。证书上界给 $C k_n e^{-(n-21)m_R(t+x)}$，用[质量在固定紧段上一致有界](test.md#不需磁场的质量紧性)吸收 $21m_R(t+x)$。若 $t+x<0$ 则只用点积不超过一。取 $R$ 充分大，所有涉及的实参数仍为正耦合。

## 两条割段的调和测度

给 $\Lambda\ge4$，设 $a=\Lambda u$，先要求 $a<r/10$。在半径 $r$ 的复盘内挖去实轴上的 $[-r,-a]$ 及 $[u,r]$。从零读调和测度 $\omega$，将正、负割段及外圆分别记为 $P,N,S$。以下常数 $C$ 不依赖 $\Lambda$，
$$
  \begin{aligned}
      \omega(S)&\le C\sqrt{\Lambda}\,u/r,\qquad
          \omega(N)\le C/\sqrt\Lambda,\\
      \int |z|\,d\omega(z)&\le C_{\Lambda,r}u\log(e/u),\\
      \int_N \varphi(|z|)\,d\omega(z)
          &\le\frac{C}{\sqrt\Lambda}\int_{-1}^1
             \varphi\left(\frac{a+u y^2}{1-y^2}\right)dy
                           \qquad(\varphi\ge0).
  \end{aligned}                                                       \tag{4}
$$
为证，先忽略外圆，两条射线的补域由
$$
                         w=\sqrt{\frac{z+a}{u-z}}
$$
映到右半平面，零点的像为 $\sqrt\Lambda$。负割段的两岸在 $w=iy,\ |y|<1$，原坐标绝对值为末式自变量。半平面的 Poisson 密度为 $\sqrt\Lambda/[\pi(\Lambda+y^2)]$，加回外圆后在两岸的调和测度只减小。对 $|z|=r$，$|w^2+1|\le 2(a+u)/r$，故其像落在 $\pm i$ 的 $C a/r$ 邻域。由虚轴上这两点附近长度 $C'a/r$ 的区间给出的 Poisson 积分，在此像上至少为一个绝对正常数。用它作调和上盖即得 $\omega(S)$ 的界。对任意 $h\ge 4a$，同理 $|z|\ge h$ 处两岸的总测度至多 $C\sqrt\Lambda\,u/h$，积分即得中间式。

## 吸收左边的温差

令
$$
         \Omega_R(v)=\sup_{0\le x\le y\le L,\ y-x\le v}
                                      (m_R(y)-m_R(x)).
$$
对 $t+x<0$，$m_R(t)-0\le\Omega_R(|x|)$，因为 $m_R(0)=0$。在次调和函数 $n^{-1}\log|D_1(z)|$ 上用 (2)–(4)。在正割段 $m_R(t+x)\ge m_R(t+u)$，在负割段它至少为 $m_R(t)-\Omega_R(|x|)$，在外圆只需额外损失 $C_L$。先取 $\Lambda$ 足够大，继而对足够小 $u$，$\omega(P)\ge1/2$，得到
$$
   \Omega_R(u)
       \le C_{\Lambda,L}\left(\frac{\log n}{n}
                            +n^2 u\log(e/u)\right)
             +\frac{C}{\sqrt\Lambda}
                      \int_{-1}^1
                        \Omega_R\!\left(\frac{a+u y^2}{1-y^2}\right)dy .
                                                                    \tag{5}
$$
取 $n=\lceil u^{-1/3}\rceil$。定义 $g(v)=v^{1/3}\log(e/v)$ 在足够小的 $v$ 使用，其后延拓为常数，使其不减。对 $\lambda\ge1$ 有 $g(\lambda v)\le\lambda^{1/3}g(v)$。因 $\int_{-1}^1(1-y^2)^{-1/3}\,dy<\infty$，将 (5) 除以 $g(u)$ 后，积分项至多
$$
                   C'\Lambda^{-1/6}
                         \sup_{v\ge u}\frac{\Omega_R(v)}{g(v)} .
$$
选择 $\Lambda$ 使该系数小于 $1/2$，再取所有 $v\ge u$ 的上确界。较大的 $v$ 只用质量的一致有界性。因此 $\Omega_R(u)\le C_L g(u)$。这里上确界从正数 $u$ 起算，不需预设 $m_R$ 对温度已有任何正幂连续性。这就证明第一式。

## 零质量处去掉对数

固定证书的长宽比 $n=32$，将内半径扩大至 $kR$，中段剂量仍为 $u/T_R$。此时 (2) 换成 $\exp(C k^3|z|)$，只须用 $R$ 格胞覆盖。尤其 $k^3u$ 足够小，$D_0(u)$ 与一、$D_1(u)$ 与 $D_1(0)$ 的差都至多 $C' k^3 u$，由半径 $c k^{-3}$ 的 Cauchy 估计即得。若 $k m_R(t)\le1$，则证书下界给 $D_1(0)\ge c_0>0$。使 $k^3u$ 小至依赖这个常数，改动后点积仍有固定正下界。补回临界端部后用证书上界，得到 $k m_R(t+u)\le C$。取 $k$ 为不超过 $c/(m_R(t)+u^{1/3})$ 的最大整数，若不足一则直接使用质量在紧剂量段上的一致界。得到 (1) 第二式。
