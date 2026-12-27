# 在首次倍增处把无序带放大一个对数

研究推导，待复核。取[正场宽度](width.md)的三、四分量真实易面图和记号，单实色单位。$S=\chi_0=M_0/h$，$L_*=\mathbf E_0 D$。令 $Q=Q_L$ 是活动磁化率首次达到 $2S$ 的键差。令 $\theta=\Theta(u)$ 为[真实图的二荷包络](../stream/packet.md#允许两种键强和被动场的外腿估计)，要求 $|\kappa-\beta_*|+Q+h+L^{-1}\le u$。取
$$
     m=\theta S,\qquad
     a_4=\frac{L_*}{m},\qquad
     a_3=\frac{L_*}{m}+
              \frac{\chi_2(Q)}{h^2 S m^2}.
$$
这里 $m$ 在起始磁化率上计算，与[终点估计](age.md)中用倍增图的复腿行和只差固定倍。则
$$
     \boxed{\qquad
            Q_L\ge\frac c m\log(2+a_N^{-1}).
              \qquad}                                                \tag{1}
$$
特别四分量有 $Q_L m\gtrsim\log(2+m/L_*)$，三分量若有[宽度条件 (4)](width.md#若相界比平均步数倒数还窄)也一样。此处使用实场换色的带衰减一次矩，与[末段衰减](discount.md)相容，不需要后者的高阶估计。与仅用[一阶弱腿](../stream/packet.md#以二荷比扩大无序参数)相比，增益发生在 $m/L_*$ 无界时。

## 同一张倍增图的一次矩

在 $Q$ 上写 $r=\log(1+Q/\kappa)$，
$$
       g= \mathbf E_Q(1-e^{-rD})
                         =1-\frac{M_Q}{h\chi_Q}\ge\tfrac12 .
$$
等式和不等式用[场路换色 (1)](width.md#一阶衰减的上界)。以 $1-e^{-rD}$ 改权，按凸性有
$$
  r\,\mathbf E_Q[D e^{-rD}]
     \ge \mathbf E_Q[(1-e^{-rD})e^{-rD}]
     \ge g\exp(-r\mathbf E_Q D/g).
$$
按[弱腿 (2)](../stream/packet.md#允许两种键强和被动场的外腿估计)和[切开一步 (6)](entropy.md#换色随后截断步数)，$\mathbf E_Q D\le C\theta\chi_Q\lesssim m$。所以 $x=Qm$ 至少为一固定正常数，由 $g\le r\mathbf E_Q D$ 即知。结合带衰减一次矩的上界，
$$
         c e^{-Cx}\le
           C Q L_*+ C\mathbf1_{\{N=3\}}
                       \frac{Q^2\chi_2(Q)}{h^2 S}
                          \le C(1+x)^2 a_N .
$$
将多项式吸收到指数即得 (1)。三分量若有 $Q\chi_2(Q)\lesssim b$，中间右式至多 $C Q L_*$，因为 $b\asymp h^2 S L_*$。

由[逐壳的二荷平方和 (1)](shell.md)，可将 $a_3$ 换成
$$
          \widetilde a_3
                 =\frac{L_*}{m}+\frac1{h^2 S^{5/2}}+\frac1{h^2 S V}.
$$
为此将 $\theta$ 的邻域指数固定为该页适用的值即可。这里不要求某个未知 $Q_L$ 以前的整段满足宽度条件。

## 转为热力学相界

取固定充分小邻域 $|\kappa-\beta_*|+h\le u/3$，先固定参数送偶周期趋无穷，$S,L_*$ 用各向同性正场的极限值，$m=\Theta(u) S$。写
$$
 \bar a_4=L_*/m,\qquad
 \bar a_3=L_*/m+1/(h^2 S^{5/2}).
$$
对[真实活动有序边界](gate.md)，
$$
   \boxed{\qquad
         Q_h(\kappa)\ge c\min\{u,\ m^{-1}\log(2+\bar a_N^{-1})\}.
          \qquad}                                                   \tag{2}
$$
确实若 $Q_h<u/3$，在它上方取任意近的活动有序点，仍小于 $u/3$。依[从真实活动场撤去](../stream/torque.md#保留被动场和撤去被动场)，充分大周期的磁化率必超过 $2S_L$，于是可用该点以内的首次倍增值。取极限即得，体积项消失。其余情形平凡。

同一证明还给近似保持起始磁化率。设一列 $q\ge0$ 在所用邻域内，记 $x=q m$，$\bar a_N\to0$。若 $x=o(\log(1/\bar a_N))$，则
$$
        \chi_q/S\to1,\qquad M_q/M_0\to1
$$
对周期上、下极限同时成立。先按 (1) 排除沿段的首次倍增，再在 $q$ 上对 $g=1-M_q/(h\chi_q)$ 用同一 Jensen 式。若 $g$ 有正底，左端仍至少 $c_g e^{-C_g x}$，与 $(1+x)^2\bar a_N$ 矛盾。因 $M_q\le M_0,\ \chi_q\ge S$，两个比均趋一。

此处三分量的对数增益可以在 $h^2 S^{5/2}\to\infty$ 时结合 $m/L_*\to\infty$ 使用，前一条件等价于 $M_0/h^{1/5}\to\infty$。四分量不需要该条件。两种情形都未达到对 $Q_h L_*$ 的固定正下界。
