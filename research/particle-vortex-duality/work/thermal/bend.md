# 一荷转移的实变分与质量的三分之二次模

**条件定理，研究推导待复核。** 在[正质量紧温带](root.md)的假设下，
$$
  \boxed{\qquad
     0\le m_R(t+u)-m_R(t)
                \le C_J [u\log(e/u)]^{2/3}
              \qquad(0<u\le1,\ t,t+u\in J).
         \qquad}                                                    \tag{1}
$$
这里 $m_R(t)=R m_{\rm ax}(\beta_\chi-t/T_R)$。不加磁尺度条件。此界强于[仅用扭角系数的平方根模](root.md)。证明利用一荷能量的实变分方向，使质量有单侧二阶差分上界。复温度只用于**一段**转移算符，不要求一荷最高本征值在复参数下保持简单。

## 一个薄层的算符范数

取横截面边长 $nR$ 的方环面，$n$ 为大二幂。写 $T_b$ 为[两端各留一半面内作用的对称转移](../../../ising-to-o-n/work/lee/spectrum.md)，$\lambda_0(b),\lambda_1(b)$ 为最大本征值和一荷扇区最大本征值。相对能量用格点时间，记
$$
       a_n(t)=R\log\frac{\lambda_0(b)}{\lambda_1(b)},\qquad
       b=b_R(t).
$$
由[周期横截面估计 (3)](winding.md#绕数等于一的概率)，
$$
                 |a_n(t)-m_R(t)|\le C_J\log n/n .                  \tag{2}
$$
可将 $J$ 稍微放大仍有统一正隙。令 $Q_b$ 为[闭胞](disk.md)边长 $R$、权 $a_i$ 的单胞当温全格方差 $\mathbb E_b S_i^2$，
$$
        S_i=T_R^{-1}\sum_e a_i(e)(E_e-\bar E_b),\qquad
        d(z)=3R^3 z\bar E_b/T_R-z^2 Q_b/2 .
$$
在同一层 Haar 空间上用整个解析的算符族
$$
                   B(z)=
           \frac{T_{b-z/T_R}^{\,R}}{\lambda_0(b)^R}
                                \exp\{n^2 d(z)\}.
$$
则有
$$
             \boxed{\qquad
                    \|B(z)\|\le C_J\qquad(|z|\le c_J/n).
                   \qquad}                                         \tag{3}
$$
乘子中的方差可以发散，下面在取迹时一起减除。

确实 $B(z)^*=B(\bar z)$，故
$$
          \|B(z)\|^n\le\operatorname{Tr}(B(z)^*B(z))^{n/2}
            =\operatorname{Tr}(T_b/\lambda_0)^{nR} W_{[n]} .
$$
$W_{[n]}$ 为整个胞周期 $n$ 的[闭胞配分](disk.md)，按时间每隔一层 $R$ 胞交替取 $z,\bar z$，横向均匀。每个时间接面两侧的面内键各给一半，故反项与原作用都是精确的。迹中的实因子满足
$$
        0\le\log\operatorname{Tr}(T_b/\lambda_0)^{nR}
                                                   \le C e^{-c n} . \tag{4}
$$
由[双盖与绕数](../../../ising-to-o-n/work/continuity/winding.md#双盖恒等式)及[标准柱指数界](strip.md#较远标准柱)，同[立方环面误差](screen.md#用小环面上盖大环面)。

对热表仅需 $\log |W_{[n]}|\le C n$。在[正隙闭胞上盖 (4)](screen.md#一次体积节省)取 $k\asymp n^{1/3}$ 的小二幂，先作[棋盘缩周期](disk.md#棋盘比较的接缝)，每个长 $k$ 的块在小环面的复制允许任意共轭反射。因 $|z|\le c_J/n$，每块对数至多 $C k^3 |z|^2+C e^{-c k}$，块数 $(n/k)^3$，故得所需界。也可用[无零盘的三阶余项](disk.md#结论)直接在本环面估计，低阶多项式总模至多 $C n^3(e^{-cn}|z|+|z|^2)$。取 $n$ 次根得 (3)。

## 只需真空有隙

由 (4)，真空外的 $B(0)$ 谱一致落在 $[0,e^{-c'}]$。事实上 $T_b$ 正，真空最大本征值简单，余下本征值的 $nR$ 次幂归一和至多 $C e^{-cn}$。用 (3) 的 Cauchy 界，在更小盘 $|z|\le c_J'/n$ 上 $\|B(z)-B(0)\|$ 小于该隙的四分之一。故以一为心、半隙为半径的圆上 resolvent 一致有界，围住的投影沿盘保持秩一。其本征值 $\Lambda_0(z)$ 可取有界全纯对数，实轴即最大本征值。对 $|h|\le c_J'/(2n)$，
$$
     |\log\Lambda_0(h)+\log\Lambda_0(-h)-2\log\Lambda_0(0)|
                                          \le C n^2 h^2 .          \tag{5}
$$

在一荷扇区只取 $B(0)$ 的单位最大本征向量 $v$。由 (2)，$b_v(0)=\langle v,B(0)v\rangle=e^{-a_n(t)}\ge c_J>0$，故 $b_v(z)$ 在 $|z|\le c_J''/n$ 的小盘有同样的有界全纯对数。这一盘不要求一荷本征值谱隙。对实 $h$ 的一荷最大本征值 $\Lambda_1(h)$，正转移给
$$
     \log\Lambda_1(h)\ge\log b_v(h),\qquad
     \log\Lambda_1(0)=\log b_v(0).
$$
对 $\log b_v$ 用 (5) 的同一估计，得 $\log\Lambda_1$ 的对称二阶差分**下界** $-C n^2 h^2$。因为 $\log(\Lambda_0(h)/\Lambda_1(h))=a_n(t+h)$，所有确定项消去。由 (2)，
$$
         m_R(t+h)+m_R(t-h)-2m_R(t)
                   \le C_J(n^2 h^2+\log n/n)
                                    \qquad(0<h\le c_J'''/n).        \tag{6}
$$

## 向左倍增

选二幂 $n\asymp[h^{-2}\log(e/h)]^{1/3}$，充分小的 $h$ 满足 (6)。上界成为 $C_J [h\log(e/h)]^{2/3}$。记 $D(s,h)=m_R(s)-m_R(s-h)$。在 (6) 用中心 $s-h$ 即得
$$
               D(s,h)\le\tfrac12 D(s,2h)
                              + C_J [h\log(e/h)]^{2/3}.
$$
把 $h$ 加倍到一个固定小常数，使用扩大温带的余隙和质量上界，余项至多 $C_J h$。各步贡献按 $2^{-j/3}$ 可和。再由单调性，得 (1)。原格比较传至共同极限。

## 含质量零点的形式

在[全温段换基温](length.md)的记号下可取 $1<\alpha=2\gamma<3/2$、$y=3-\alpha$。改选 $t_1$ 的一枚实际相关长度 $S$，令 $M=m_R(t_1)>0$，$u=t_1-t_0$。对 $0<u\le c_L M^y$ 在新基温用 (1)，得
$$
       m_R(t_1)-m_R(t_0)
            \le C_L M\,\left[\frac{u}{M^y}
                             \log\left(\frac{e M^y}{u}\right)
                        \right]^{2/3}.                               \tag{7}
$$
用到的[小环面上盖](screen.md)在新基温的输入仅为单胞表的固定盘系数、实小邻域正隙及临界柱上盖，详见[当温包络](length.md#改用当温作基准)。若 $u> c_L M^y$，直接用 $M$ 上界。由 $2/3>1/y$，(7) 给全段
$$
             \boxed{\quad
                   |m_R(t_1)-m_R(t_0)|\le C_L u^{1/y}.
                     \quad}                                        \tag{8}
$$
同样用 $M^r-m_R(t_0)^r\le r M^{r-1}[M-m_R(t_0)]$，对于 $1\le r<2y/3$ 得 $m_R^r$ 在全段一致 $r/y$-Hölder，在 $r=2y/3$ 得一致的 $[u\log(e/u)]^{2/3}$ 模。特别 (8) 在整个紧温段严格优于平方根。若所给 $\gamma$ 较大，可先稍减至本节范围。
