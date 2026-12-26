# 一根非单位绕线的代价和同余类

**研究推导，待复核。** 采用[有限环面零模](harmonic.md)的假设，$D_R(k)=-\log z_R(k)$，$Z=K/\sqrt R$，极限恒源压强在零的二次系数为 $\sigma$。这里只要求有一个**固定非零**整数周期 $k_0$ 使
$$
                          \sup_R R D_R(k_0)<\infty .                \tag{1}
$$
不要求单位周期已满足这个条件。先取指定环面列工作。

## 同余类上的局部极限

有某个正整数 $b$ 使 $R D_R(bu)\le C_b$，$u$ 为任一坐标单位向量。确实取 $k_0$ 的任一非零分量 $k_{0,j}$，设 $b=2|k_{0,j}|$。由[周期差分式 (3)](scale.md#不付零周期归一代价)，以该分量反号的向量为另一份，
$$
          D_R(bu)\le 4D_R(k_0).
$$
用置换对称即可。若已知轴向 $k_0=b u$，可直接用原来的 $b$。由[代价下界](scale.md#结论)中只用极限恒源的单向证明，$\sigma>0$。

在 $\Gamma=(\mathbb Z/b\mathbb Z)^3$ 的每个类 $\gamma$ 上，沿任一子列都可再取共同的子列，使有连续函数 $f_\gamma$ 满足
$$
 \begin{aligned}
    &\sup_{k\bmod b=\gamma}
            |z_R(k)-f_\gamma(k/\sqrt R)|\longrightarrow0,\\
    &0\le f_\gamma(x)\le e^{-|x|^2/(2\sigma)},\qquad
                f_0(0)=1,\qquad f_0(x)\ge e^{-C|x|^2}.
 \end{aligned}                                                       \tag{2}
$$
置 $J=\sum_\gamma\int_{\mathbb R^3}f_\gamma(x)\,dx$，则 $0<J<\infty$ 且
$$
  \sup_{k\in\mathbb Z^3}
     \left|R^{3/2}\Pr(K=k)-\frac{b^3}{J}
                                f_{k\bmod b}(k/\sqrt R)\right|
                                    \longrightarrow0 .              \tag{3}
$$
从而 $Z,K\bmod b$ 的联合律趋于 $J^{-1} f_\gamma(x)\,dx$，第二变量以计数测度为底。

证明时，沿各轴使用 $D_R(mbu)\le m^2 D_R(bu)$，对非零分量不交的两向量使用反号对称及相同周期式。故
$$
                    D_R(bz)\le C_b|z|^2/R,\qquad z\in\mathbb Z^3.
$$
由[周期的正定性](harmonic.md#只看零周期原子)，
$$
             |z_R(k+bz)-z_R(k)|
                     \le \sqrt{2(1-z_R(bz))}\le C'_b |z|/\sqrt R .
$$
在每个同余网格上作线性延拓，得紧集上一致紧性。上界用[有限环面的实源上界 (1)](harmonic.md#统一上界与反向判据)及[原子代价下界 (4)](scale.md#不付零周期归一代价)，尾部用裸 Maxwell 界。归一化 Riemann 和给 (2)–(3)。

## 两个子群

写 $a_\gamma=f_\gamma(0)$。则 $a$ 是有限群上的非负正定函数，且
$$
     a_{\gamma+\eta}a_{\gamma-\eta}\ge a_\gamma^2 a_\eta^2,\qquad
        \Gamma_1=\{\gamma:a_\gamma=1\}
             \ \subseteq\ \Gamma_+=\{\gamma:a_\gamma>0\}
                   \ \subseteq\ \Gamma
$$
均为子群。只需用固定整数代表取极限即可，改变代表由同余类等度连续性消去。更具体地，

* $f_{\gamma+\eta}=f_\gamma$ 若 $\eta\in\Gamma_1$，由正定性对固定代表作差。
* $f_\gamma$ 恒零若 $\gamma\notin\Gamma_+$，此时原周期落在该类的概率趋零。
* $f_\gamma$ 处处严格正若 $\gamma\in\Gamma_+$，具体有 $f_\gamma(x)\ge a_\gamma^2 f_0(x)^2$。

后两项直接以固定代表 $l$ 及 $m\in b\mathbb Z^3$，$m/\sqrt R\to x$，对 $z_R(l\pm m)$ 用[差分式 (3)](scale.md#不付零周期归一代价)和 $z_R\le1$。反过来在中心 $l+m$ 用步长 $m$，有 $z_R(l)\ge z_R(l+m)^2 z_R(m)^2$。

固定周期中代价趋零、代价有界和代价为 $O(1/R)$ 的三种集合，各自都是 $\mathbb Z^3$ 中含 $b\mathbb Z^3$ 的子群。前两种在所取列上分别是 $\Gamma_1,\Gamma_+$ 的原像。按立方对称，任何这类子群 $\Lambda$ 必为以下之一乘一正整数，
$$
  \mathbb Z^3,\qquad
  \{k:\ k_1+k_2+k_3\equiv0\pmod2\},\qquad
  \{k:\ k_1\equiv k_2\equiv k_3\pmod2\}.
$$
确实先除去所有分量的共同最大公因数。由单分量反号及 Bézout，除后的整格子群含 $2\mathbb Z^3$。模二约化后得到非零置换不变子空间。若含重量一向量则为全空间，若含重量二向量则含整个偶和空间，若只有重量三非零向量则为常量线。三种可能已尽。

## 取得最佳常数时

若进一步有
$$
               \lim_R 2R D_R(k_0)/|k_0|^2=\sigma^{-1},              \tag{4}
$$
则所有 (2) 中的函数都是同一个高斯乘各自的 $a_\gamma$，
$$
      f_\gamma(x)=a_\gamma e^{-|x|^2/(2\sigma)}.
$$
特别 $Z$ 的弱极限为高斯，与剩下的有限同余类变量独立。非单位周期情形允许周期概率有同余类因子。

先证明上面所取 $b u$ 也达到 (4)。取 $l$ 为 $k_0$ 只反第 $j$ 个分量所得的向量。由[周期差分上界 (3)](scale.md#不付零周期归一代价)，
$$
        D_R(k_0+l)+D_R(k_0-l)\le4D_R(k_0).
$$
由[单个周期下界 (5)](scale.md#不付零周期归一代价)，右端在乘 $2R$ 后的极限恰等于左端两项的下极限界之和，因为 $|k_0+l|^2+|k_0-l|^2=4|k_0|^2$。于是 $k_0-l=\pm b u$ 也达到最佳数。再用各轴幂界，任意 $x$ 都可选 $k_R\in b\mathbb Z^3$ 使 $k_R/\sqrt R\to x$，$D_R(k_R)\to |x|^2/(2\sigma)$。

应用[等号的相对熵证明](harmonic.md#用单个绕数触发等号)，平移 $k_R$ 不改变模 $b$ 的类。故 (4) 所触发的指数倾斜等于平移的恒等式在每个同余类上分别成立。每一非零极限分量的对数矩母函数因此恰为高斯二次型，得上述密度。这里不从 (1) 推出 (4)，也未认定周期的这些算术子群和点单极长程序的荷子群相同。
