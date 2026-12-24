# 窗口首零点和远腿的四阶改进

研究推导，待复核。任意有限零场铁磁单位球面图，$N\ge4$，无需顶点数或耦合上界。实非负窗口 $a,f$ 也可只取单点。记
$$
 s_f=\sum_i f_i s_i,\quad C_{af}=s_a\cdot s_f,\quad
 g_{af}=\langle C_{af}\rangle,\quad \|f\|_g=\sqrt{g_{ff}}.
$$
以不同分量 $X,Y$ 定义
$$
 B_{ai|bj}=g_{ai}g_{bj}-N^2\langle X_a X_i Y_b Y_j\rangle,
 \qquad D(a,b;f)=B_{af|bf}.
$$
四重线性延拓适用于所有读数。字母 $i,j$ 单独出现时指点。以下 $C,c$ 是绝对常数。

## 结论

对 $f$ 的质量和为一，$a$ 可取任意非负权，有
$$
 \boxed{\qquad
    N\big|\operatorname{Cov}(C_{ai},|s_f|^2)\big|
                      \le C(g_{ai}+g_{af})\,\|f\|_g .
 \qquad}                                                           \tag{1}
$$
因而若 $f,l$ 都是概率权，且 $g_{aj}\le C_0 g_{ai}$ 于两份支撑，则
$$
   \frac N{g_{ai}}\big|\operatorname{Cov}(C_{ai},C_{fl})\big|
        \le C(1+C_0)(\|f\|_g+\|l\|_g) .                             \tag{2}
$$
对 $g_{ai}>0$ 只须用 $2s_f\cdot s_l=4|s_{(f+l)/2}|^2-|s_f|^2-|s_l|^2$。相比[远腿四阶估计](../../../ising-to-o-n/work/phase-diagram/leg.md#一四腿估计中的分量数)，(2) 在一对标签各自展宽时额外得到窗口范数的小因子，另一对仍可取任意远的固定两点。

## 首根的位置

对任一非零非负 $f$，令 $\gamma=g_{ff}$。齐次场形状 $f$ 的归一化配分
$$
                F(z)=\left\langle e^{\sqrt{2z}\,X_f}\right\rangle
$$
只有负实根，见[平面荷的极点展开](../../../ising-to-o-n/work/dimer-hit/cubic/charge-pole.md)。最接近零的根记作 $-\rho$。则
$$
                          \rho\ge c N^2/\gamma .                     \tag{3}
$$
这里用到了高维球面。由 $F(z)=\prod_l(1+z/\rho_l)$ 逐系数比较 $e^{z\gamma/N}$，再用给定 $|s_f|$ 后的均匀方向矩，
$$
        \left\langle |s_f|^{2k}\right\rangle
                   \le\gamma^k\prod_{j=0}^{k-1}(1+2j/N).
$$
取 $k=N$，则 $\Pr(|s_f|>3\sqrt\gamma)\le3^{-N}$。记 $\phi(t)$ 为球面第一坐标的特征函数。它满足
$$
       \phi''+(N-1)\phi'/t+\phi=0,\qquad
       \phi(0)=1,\quad\phi'(0)=0 ,
$$
直接代球面矩级数即可。在首个零点之前，$u=-\phi'/\phi$ 满足 $u'=1-(N-1)u/t+u^2$，$u\sim t/N$。在 $0<t\le N/3$ 上，$2t/N$ 是严格上解，故 $\phi(t)\ge e^{-t^2/N}$，零点本身也不能在该段。由此 $0\le t\le N/(9\sqrt\gamma)$ 时
$$
       F(-t^2/2)\ge (1-3^{-N})e^{-N/9}-3^{-N}>0 ,
$$
得 (3)。

## 同号荷按一个窗口求和

对非负 $a,b$，$D(a,b;f)$ 关于实列 $f$ 是半正定二次型，由[四腿核](../../../ising-to-o-n/work/continuity/cut.md#两个交叉配对)即得。还需要如下估计，允许 $a$ 在 $f$ 支撑外，
$$
       0\le D(a,f;f)=\sum_j f_j D(a,j;f)
                              \le \frac C N g_{af}\gamma .          \tag{4}
$$
先令 $f$ 逐点正。取 $Z=(X+\mathrm iY)/\sqrt2$，对 $\mathcal P(p)=\langle e^{Z_p+\bar Z_f}\rangle$ 使用[同一极点展开](../../../ising-to-o-n/work/dimer-hit/cubic/charge-pole.md#结论)。在 $p=zf$，沿 $a$ 微分一次有
$$
             \partial_a\log\mathcal P(zf)=
               \sum_l\frac{\alpha_l(a)}{z+\rho_l},\qquad
               \alpha_l(a)\ge0 .
$$
在 $z=0$ 左端为 $g_{af}/N$，对 $z$ 微分再取负为 $D(a,f;f)/N^2$。确实二次对数微分的负值是
$$
 \langle Z_a\bar Z_f\rangle\langle Z_f\bar Z_f\rangle
                       -\tfrac12\langle Z_a Z_f\bar Z_f^2\rangle ,
$$
由旋转对称性即为所述量。于是 (3) 给出 (4)，一般 $f$ 由连续性。

对任意非负 $b$，可以把它从窗口中单独抽出。事实上有
$$
       N D(a,b;f)\le C\left(
               g_{af}\|b\|_g\|f\|_g+g_{ab}\|f\|_g^2\right).          \tag{5}
$$
可设两范数非零，取 $t=\|f\|_g/\|b\|_g$，$w=f+t b$。因 $D$ 对第二槽线性且在非负锥上非负，
$$
 N t D(a,b;w)\le N D(a,w;w)
                 \le C(g_{af}+t g_{ab})\gamma .
$$
又 $ND(a,b;b)\le C g_{ab}\|b\|_g^2$。用 $D(a,b;\cdot)$ 的半范数三角式，$D(a,b;f)\le2D(a,b;w)+2t^2 D(a,b;b)$，即得 (5)。

## 回到点积

置 $B_1=B_{ai|ff}, B_2=B_{af|if}=D(a,i;f)$。用 $D(a,f;\cdot)$ 的 Cauchy 不等式于 $i,f$，
$$
   N |B_1+B_2|
      \le 2 N\sqrt{D(a,f;i)D(a,f;f)}
      \le C\sqrt{(g_{ai}\sqrt\gamma+g_{af})g_{af}\gamma}.
$$
而 $0\le NB_2\le C(g_{af}\sqrt\gamma+g_{ai}\gamma)$。由旋转不变四阶张量
$$
      N\operatorname{Cov}(C_{ai},|s_f|^2)
                        =-NB_1+2(g_{af}g_{if}-B_2).
$$
现在 $g_{if}\le\sqrt\gamma\le1$，于是 (1) 成立。
