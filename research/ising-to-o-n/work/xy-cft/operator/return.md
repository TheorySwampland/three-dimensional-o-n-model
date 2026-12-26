# 自由端中央层与同一时长的热回返

**原格推导，待复核。** 三维最近邻零场自由 XY，取 $\beta_\chi$。用[自由横截面真实传递](../../lee/spectrum.md#传递算子)，横截面 $B_R=[-4R,4R]^2$，每段两端各计入一半层内能量。积分用整层 Haar 概率。写 $T=K/\lambda_0$，$\Omega$ 为正的单位首向量，$H=-\log T$。设
$$
       f_m=T^m1,\quad Z_m=\langle1,T^m1\rangle,\qquad
       u_m=\frac{f_m^2}{Z_{2m}},\quad d_m(x)=T^{2m}(x,x).
$$
$u_m$ 是长 $2m$ 的自由端柱中央层的概率密度，$d_m$ 为**未再除热迹**的周期对角。$t_m$ 是长 $m$ 时两端整体钉住的相对角曲率。

## 相同时间的逐点界

有
$$
 \boxed{\begin{aligned}
      d_m(x)&\le C_m (Z_{2m}/Z_m)^2 u_m(x),\\
      u_{2m}(x)&\le (Z_{2m}/Z_{4m})d_m(x)
                                      \le C_{2m}^{1/2} d_m(x),\\
      1&\le\operatorname{Tr} T^{2m}\le C_m(Z_{2m}/Z_m)^2\le C_m,
 \end{aligned}\qquad C_m=\exp[2\log(2)(2t_m+t_{2m})].}               \tag{1}
$$
对每个固定 $a>0$，在 $m\ge aR$ 时 $C_m$ 有统一上界。特别，凡 $\xi$ 为 $H\le b/R$ 上的单位向量，就同时有
$$
       |\xi(x)|^2\le e^{2mb/R}d_m(x)
                           \le e^{2mb/R} C_m u_m(x).                \tag{2}
$$
没有按低能空间的维数付费。参照是同一自由横截面的两端开放柱。这里还不能把 $u_m$ 换成无限柱的 $\Omega^2$。

固定任一格点角型 $x$，把 $T^m(x,y)$ 对 $y$ 归一到积分为一。按[任意角度与全对齐比较 (3)](../../ising-ii/annulus/twist.md#任意角度与全对齐比较)，每个 Fourier 系数的模不超过固定 $x=\mathbf0$ 时相应系数。用 Parseval 得到
$$
          \frac{T^{2m}(x,x)}{f_m(x)^2}
                   \le\frac{T^{2m}(\mathbf0,\mathbf0)}
                              {f_m(\mathbf0)^2}.                    \tag{3}
$$
这是对任意确定端型的归一化比较。

记 $a_l=f_l(\mathbf0)/Z_l$，即长 $l$ 的自由端柱首层在全零角处的概率密度。由[两端正交钉扎 (7)](../../ising-ii/annulus/twist.md#正交钉扎的负比较)及[相对角零点分解](../../lee/phase/angle.md)，
$$
       T^l(\mathbf0,\mathbf0)\le 2^{2t_l} Z_l a_l^2 .
$$
在长 $2m$ 柱的中面条件化。任一中面角型下，首面全零密度由中面全零时的值上盖，按前述全对齐比较逐个 Fourier 系数使用 Fejér 核即可。中面自身的层内能量既已给定，可以只在每个半柱计一半。因此
$$
              a_{2m}\le \frac{T^m(\mathbf0,\mathbf0)}{f_m(\mathbf0)}
                           \le 2^{2t_m} a_m .
$$
合入 (3) 得首行。积分并用 $T$ 的首值为一、$Z_{2m}\le Z_m$ 得第三行。对 $f_{2m}(x)=\langle T^m(x,\cdot), f_m\rangle$ 用 Cauchy 得第二行第一式，再用第三行已得的 $Z_{2m}/Z_{4m}\le C_{2m}^{1/2}$。最后写 $\xi=T^m e^{mH}\xi$ 得 (2)。

## 尺度、谱隙及自由端投影

由[全尺度柱曲率](../cofinal/bound.md#从命中纪录到相邻的全部半径)及[端面分片](../../lee/spectrum.md#较短柱体与纪录半径)，$m\ge aR$ 时 $t_m\le C_a$。进一步在 $m\ge R$ 时 $t_m\le C R/m$。具体将长柱切成 $k\asymp m/R$ 段，各段长在 $R$ 与 $2R$ 之间。在内部截面各加一组硬端，转角线性分成 $k$ 份。按[相位 Rayleigh 比较](../../lee/phase/rayleigh.md)，加端不会降低这一相位方向的费用。加端前只有首末两个端而内层自由，加端后各段费用之和至多 $C/k$。

因而取充分大的固定 $A$ 后，在 $m=\lceil AR\rceil$ 有 $\operatorname{Tr}T^{2m}-1\le1/2$，所有真空正交能量至少 $c/R$。再按谱分解可得
$$
     \operatorname{Tr}T^{2m}-1\lesssim e^{-c m/R},\qquad
       \frac{Z_{2m}}{\langle\Omega,1\rangle^2}-1
                                       \lesssim e^{-c m/R}
                     \qquad(m\ge R).                               \tag{4}
$$
第二式先对 $m,2m,4m,\ldots$ 逐次用 (1)，得 $Z_{2m}/\langle\Omega,1\rangle^2\le\exp(CR/m)$，再从 $m=R$ 用谱隙。特别 $\sqrt{u_m}$ 与 $\Omega$ 的二范数差在长宽比趋无穷时指数小。这仍是加性误差。

## 一次换参考的充要条件

取任意 $R\to\infty$。对非负密度列 $v_R$，这里用 $v_R\triangleleft\Omega^2$ 表示凡 $\int_{A_R}\Omega^2\to0$ 便有 $\int_{A_R}v_R\to0$。下列三条等价。

* 对一组 $m_R\asymp R$ 有 $u_{m_R}\triangleleft\Omega^2$。
* 对每组 $m_R\asymp R$ 有 $d_{m_R}\triangleleft\Omega^2$。
* 对每个固定 $b>0$，$H\le b/R$ 的所有单位向量的平方相对 $\Omega^2$ 一致绝对连续。

第一条按 (2) 推第三条。由 (1) 的热迹上界，$H\le b/R$ 的维数至多 $C e^{2b}$。在 $d_m$ 的谱和中，$H>b/R$ 部分的总质量至多 $e^{-mb/R}\operatorname{Tr} T^{2\lfloor m/2\rfloor}$。故第三条给第二条。取偶数长度再由 (1) 第二行回到第一条。反过来 $\Omega^2\le d_m\le C_a u_m$ 已由 (1) 成立。

按基态方程，更直接的表达是
$$
      \frac{\Omega(x)}{\sqrt{u_m(x)}}
               =\sqrt{Z_{2m}}\int
                   \frac{T^m(x,y)}{f_m(x)}\Omega(y)\,dy .           \tag{5}
$$
故上述第一条等价于使 (5) 低于 $\epsilon$ 的 $u_m$ 概率在 $\epsilon\downarrow0$ 时一致趋零。这要求一枚正函数在一组端点分布下的平均，(3) 已控制该端点密度的二范数，却没有给其与 $\Omega$ 的相对重叠下界。

该结论在自由横截面内把全部低能态的角稀有问题化为一份普通自由端中央层的反向绝对连续。要用于[双孔共同标签](../armmotion/label.md)，还需这个方向及从有限截面到无限面的局部传递。本页没有把有限截面的结论直接应用于整面量子制备。
