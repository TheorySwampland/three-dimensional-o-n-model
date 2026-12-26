# 用此前任意一档的二荷比降低留盒开路步数

研究推导，待复核。三维最近邻球面，固定任意 $N\ge2$，在 $\beta_*$ 取零场平移不变参考态 $\pi$。沿用[临界两枚外腿](../fieldpower/outer.md)的复二点 $F(i,j)=\pi(z_i\bar z_j)$、$X_l$、$H_{uv}(i)=\pi(z_i^2\bar z_u\bar z_v)$ 和 $\theta_s=s^3 B(s)/X_s$，置
$$
           q(l)=\min\big(\{1\}\cup\{\theta_s:1\le s\le l\}\big).
$$
[冻结弱侧](step.md)的 $X_l$ 是本页的一半。照该文按 $\pi$ 抽活动半径 $r$，在 $\gamma=\beta_*-\delta$ 取自由核 $K^r_\gamma$，含两端半径，用单实轴归一。维数一或二，须小于 $N$。另允许 XY 取二维，此时半径恒一且核是实际自由 XY 二点。

## 留盒和全格

对 $R\ge4l$，$0\le\delta\le\beta_*/2$，有
$$
 \boxed{\begin{aligned}
    0\le \frac{X_l}2-\sum_{x\in Q_l}\pi K_{Q_R,\gamma}^r(0,x)
        &\le C X_l\left(\frac lR+\delta q(l) X_l\frac Rl\right),\\
         \sum_{x\in Q_{4l}}\pi K^r_{Q_{Al},\gamma}(0,x)
        &\ge c X_l\exp[-C\delta q(l) X_l] .
 \end{aligned}}                                                     \tag{1}
$$
$A$ 是充分大的固定整数。特别对所有充分小的 $\delta>0$，
$$
 \boxed{\quad
      \Xi_\delta=\sum_x \pi K^r_\gamma(0,x)
         \ \ge\ \frac{c}{\delta\,q(\lfloor\delta^{-1/2}\rfloor)} .
        \quad}                                                       \tag{2}
$$
若 $\inf_s\theta_s=0$ 就有 $\delta\Xi_\delta\to\infty$，$q$ 有幂降时给出严格下幂。这里仍保留抽表的原温度，真实邻温见[二至四分量的比较](../fieldpower/thermal.md#真实温度的结论)。只在 $\beta_*$ 用了原单元的临界弱腿估计。

## 任意磁窗

取任意确定的有限非负表 $f$，令 $p_i=F(i,f)$。对边长 $s$ 的格胞 $D$，令 $D'$ 为其同心三倍放大，边界取整使 $i+Q_s\subset D'$ 对所有 $i\in D$ 成立。则
$$
  \boxed{\quad
     \sum_{i\in D} H_{ff}(i)
          \le C\theta_s \max_{i\in D}p_i
                                   \sum_{i\in D'} p_i .
      \quad}                                                        \tag{3}
$$
确实，[换端式 (3)](../fieldpower/outer.md#两次使用同一枚外腿)在每个 $i$ 给
$$
         X_s H_{ff}(i)
           \le4p_i\sum_{y\in i+Q_s}H_{fy}(i).
$$
对 $i$ 求和，放大到 $D'$，用[一根弱腿的时间矩 (1)](../../../ising-to-o-n/work/non-gaussianity/twoplane/weak.md#任意有限分量原图上一根弱腿的时间矩)取一次矩。$\sum_{i,y\in D'}H_{fy}(i)\le C s^3 B(s)\sum_{i\in D'}p_i$，即证 (3)。此式也适用于一根固定外腿，允许 $f$ 穿过 $D$。近邻标记 $\pi(z_i z_j\bar z_f^2)$ 只须再乘固定常数，见[实标签的移动](../fieldpower/outer.md#两次使用同一枚外腿)。

## 总步数

取 $f=\mathbf1_{Q_{2l}}$。对 $1\le s\le l$ 用格胞平铺 $Q_R$，按每个胞是否靠近 $Q_{2l}$ 分开。中心距原点不超过 $10l$ 的部分，在全部放大胞里 $p_i\le C X_l$。中心距原点在 $t$ 至 $2t$ 的其余各档，在放大胞内由[点值与盒平均](../../../ising-to-o-n/work/periodic-threshold/chord.md)有 $p_i\le C l^3 X_t/t^3$。放大胞重叠有界，故
$$
    \sum_{i\in Q_R}H_{ff}(i)
      \le C\theta_s\left(l^3 X_l^2+
              l^6\sum_{t=2^j l,\ l\le t\le 2R}X_t^2/t^3\right)
      \le C\theta_s l^3 X_l^2(R/l).
$$
末步同[留盒步数 (5)](step.md#全格的求和)。也可取该文原界，把 $\theta_s$ 换为一。至此在右端取最小值，得 $q(l)$。由该文 (3)–(4)，这就控制了真实普通开路在盒内的总步数，包括重复。所有估计在固定 $l,R$ 后先对充分大周期取上极限。照该文以两端 $u,u+x$ 在 $u,x\in Q_l$ 上平均，逃出大盒的部分仍只用触面反射，得到 (1) 首行。

为证次行，使用同一窗 $f$ 和边界半径 $A_0 l$。充分大固定 $A_0$ 使留盒质量至少为 $c l^3 X_l$，因为全质量至少是这个量级，出盒质量至多 $C l^3 X_l/A_0$。在这部分质量上归一化，平均步数至多 $C q(l) X_l$。保留每步 $(1-\delta/\beta_*)$，用 Jensen 和[逐表留路下界 (3)](step.md#单边的费用)，得到
$$
           \pi K^r_{Q_{A_0 l},\gamma}(f,f)
             \ge c l^3 X_l e^{-C\delta q(l)X_l}.
$$
将每个起点平移到原点，盒放大到 $A=A_0+2$ 即得 (1)。最后取 $k=\lfloor\delta^{-1/2}\rfloor$。因 $X_k\lesssim k^2,\ X_l\to\infty$ 且相邻倍数比有界，可取 $l\ge k$ 使 $X_l\asymp1/[\delta q(k)]$。用 $q(l)\le q(k)$ 即得 (2)。
