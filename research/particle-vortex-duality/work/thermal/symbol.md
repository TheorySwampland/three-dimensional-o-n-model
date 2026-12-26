# 全格整数流二点在所有频率的质量尺度

**条件定理，研究推导待复核。** 三维最近邻零场自由 XY，假设 $\beta_c=\beta_\chi$ 的标准柱曲率一致有界。取 $\beta_c/2\le b\le\beta_c$，$m=m_{\rm ax}(b)$。在键中点约定下，$\widehat K_b(p)$ 表完整的整数净流协方差，含实际同键接触项，
$$
          K_b(e,f)=\mathbf1_{e=f} b\,\mathbb E_b\cos\nabla_e\theta
                                   -\mathbb E_b j_e j_f .
$$
置 $p\in[-\pi,\pi]^3$，$d_i=2\sin(p_i/2)$，$\Pi(d)=I-dd^{\mathsf T}/|d|^2$。

## 结论

有与温度及频率无关的正常数 $c,C$ 使
$$
      \boxed{\qquad
          c\frac{|d|^2}{m+|d|}\Pi(d)
             \ \preceq\ \widehat K_b(p)\
             \preceq C\frac{|d|^2}{m+|d|}\Pi(d).
      \qquad}                                                       \tag{1}
$$
零频三项均取零。特别任一 $R m_{\rm ax}(b_R)\to\mu<\infty$ 的标度列，若有[完整质量表示](../bound/heating.md#结论)，则其横向系数满足
$$
             F(u)\asymp\frac{u^2}{\mu+u},\qquad
             F(u)=\int\frac{u^2}{u^2+M^2}\,d\rho(M),\qquad
                         \inf\operatorname{supp}\rho=2\mu .
                                                                    \tag{2}
$$
比较常数与 $\mu$ 及所取列无关。这里不要求同列磁场非退化。对物理质量正的流而言，低频二次系数与质量倒数同阶。

## 硬频和上界

先有 $\widehat K_b(p)\succeq c |d|^2\Pi(d)$。对任一紧支实边表，保留一组互不相交的单位方片，删去其余全部边。由[相位的增边比较](../../../ising-to-o-n/work/lee/phase/rayleigh.md)在零处二阶化，方差只减小。每个孤立方片上的净流为一枚沿环方向的整数，权正比于 $I_{|n|}(b)^4$，其方差在该紧温带一致为正。将全部方片按方向及起点坐标模三分成固定多组，组内无交点，合并便给所有方片离散环量的平方和下界。Fourier 化即为所述不等式。上界 $\widehat K_b\preceq b I$ 和 $\widehat K_b d=0$ 由两种表示及守恒。

令 $x$ 为两键中点差。由[全距离流界 (1)](rate.md#逐距离及谱权)，取间距最大的一根坐标轴作反射，得
$$
                |K_b(e,f)|\le C(1+|x|)^{-4}e^{-c m |x|}.           \tag{3}
$$
具体在两键之间放置一张中间镜面，两边各自的反射平方都是法向或切向轴值，距原间距的最大坐标只差有界格数。$|x|>\xi$ 时用 $(1+m|x|)^4$ 吸收在指数内。故乘子连续，零频由守恒和所有方向的连续性给零。中点约定下全反演给偶实矩阵，故各位移可用 $\cos(p\cdot x)-1$。按 (3) 求和得
$$
                   \|\widehat K_b(p)\|
                       \le C\min(|p|,|p|^2/m)
$$
第二项只在 $m>0$ 时使用。因 $|p|\asymp |d|$，得到 (1) 上界。

## 缩放频率和小于质量的频率

对任意固定 $B<\infty$，在 $m\le B|p|$ 区域已有
$$
                  \widehat K_b(p)\succeq c_B |p|\,\Pi(d).
                                                                    \tag{4}
$$
否则由硬频估计，取坏列 $p\to0$，选二幂 $s$ 使 $1\le s|p|\le2$，可令 $s p\to v\ne0$，$s m\to w<\infty$，单位横向坏向量收敛至垂直 $v$ 的单位向量。由刚证的临界上界，[热态完整二点 (1)–(2)](../bound/heating.md#结论)的紧性条件成立。取进一步极限，$s\widehat K_b(p)\to F(|v|)\Pi(v)$。上界 $F(u)\le C u$ 排除无穷质量接触项及零质量原子。正测度非空，因为[真实缩放谱底](edge.md)在该列给非零分离流二点。故 $F(|v|)>0$，矛盾。这一步也说明 (2) 所用质量测度的支撑下端恰为 $2w$，因为在时间轴上法向分离核为
$$
             \int\frac{1+M t}{2\pi t^3}e^{-M t}\,d\rho(M),
                  \qquad t>0 .
$$
它的指数率就是 $\inf\operatorname{supp}\rho$。对一般非二幂列，如有完整质量表示，同样由 (1) 和此式得到 (2)。

对 $m>0$ 用 (3) 在原点作 Taylor 展开，
$$
          \widehat K_b(p)=\chi_J(b)(|p|^2 I-p p^{\mathsf T})
                                      +O(|p|^4 m^{-3}) .           \tag{5}
$$
二次项的形式由立方对称与守恒已决定。对角项只有 $A p_i^2+B\sum_{j\ne i}p_j^2$，非对角项为 $D p_i p_j$，与 $p$ 相乘恒零使 $A=0,D=-B$。余项取 (3) 的四阶绝对矩。故 $\chi_J(b)\le C/m$。反向读垂直于流向的轴乘子 $k_b(u)=\widehat K_{b,00}(0,u,0)$。其时间层和在正距离处为非负实角流正谱矩，见[层和的谱支撑](../bound/heating.md#质量下限和零动量斜率)。于是
$$
             k_b(u)=2\sum_{n\ge1}(1-\cos(nu))a_n
                  \le u^2\sum_{n\ge1} n^2a_n=u^2\chi_J(b),
                    \qquad a_n\ge0 .
$$
对充分小 $m$ 在 (4) 取 $u=m$，得 $\chi_J(b)\ge c/m$。$m$ 有正下界时直接用硬频估计在零处的二次项。故 $|p|\le c' m$ 时可在 (5) 吸收余项，横向单位向量与 $p$ 的夹角因子也一致远离零。其余频率由 (4) 覆盖，证毕。

## 阈值附近和高质量谱量

由 (2) 可取绝对常数 $A>1,c>0$，使
$$
          \rho([0,u])\le C u,\qquad
          \rho([u, A u])\ge c u\qquad(u\ge\mu,\ u>0).
                                                                    \tag{6}
$$
事实上第一式只用乘子上界，对所有正 $u$ 成立。在频率 $v=D u$ 读下界 $F(v)\gtrsim v$，去掉 $M<u$ 损失至多 $C u$，去掉 $M>Dv$ 用第一式的二进和至多 $C v/D$。取 $D$ 足够大即得，$A=D^2$。没有断言在任意短质量区间都有密度下界。

若 $\mu>0$，对任意 $\epsilon>0$ 还有
$$
                 \rho([2\mu,(2+\epsilon)\mu])
                                      \ge c_\epsilon\mu .          \tag{7}
$$
可把尺度换到 $\mu=1$，即取 $d\rho'(M)=\mu^{-1}d\rho(\mu M)$，法向轴值变为 $\mu^{-4}D_{00}(t/\mu)$。由 (1) 号[真实全距离下界](rate.md#逐距离及谱权)，对 $t\ge1$ 这个值至少 $c_\epsilon e^{-(2+\epsilon/2)t}$。由轴积分式和 (6)，$M>2+\epsilon$ 的贡献至多 $C_\epsilon e^{-(2+\epsilon)t}$。取充分大的固定 $t$ 即得 (7)。因此对任意整数 $k\ge1$，
$$
      c_\epsilon (2+\epsilon)^{-2k}\mu^{1-2k}
            \le\int M^{-2k}\,d\rho(M)
            \le C\,2^{-2k}\mu^{1-2k}.
$$
上界用 (6) 及谱下端。这些是连续极限中横向系数的全部零频矩，包含阈值与二次系数的同一质量单位。它们不能代替对规范侧谱等号的证明。
