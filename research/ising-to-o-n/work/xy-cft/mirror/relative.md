# 小重叠交界面的相对估计

**格点推导，待复核。** 取[真空酉](transport.md)的任意两个背景 $A,C$ 和直线插值 $A_s,U_s$。每步强度改变的绝对和 $M$ **不设上界**。允许有限自由横图上的任意位置和删到零。记 $\Omega_s=U_s\Omega_0$，$c_s=\langle\Omega_0,\Omega_s\rangle$，$c=c_1$。$0<\eta<1/2$ 是[原自由二点严格幂](../../large-charge/magneticpower.md)中的数。所有常数均与改动强度总和、位置数、间距及体积无关。

## 结论

对 $d\ge1$，令 $e_d=M d^{-\eta}$。有
$$
   \boxed{\qquad
      c\le\|A^d C^d\|\le c\exp(K e_d^2).
                 \qquad}                                          \tag{1}
$$
对复数 $w,z$，$d=\min(\Re w,\Re z)\ge8$，则
$$
   \boxed{\quad
     \|c^{-1} A^w C^z - A^{w+z} U_1^*\|
        \le K e_d (1+|z|/\Re z)^3 \exp(K e_d^2).
          \quad}                                                   \tag{2}
$$
尤其 $M=o(d^\eta)$ 时，虽 $c$ 可能趋零，长时间交界面除以其重叠后在整个 Hilbert 空间与真空酉交织，误差对 $e_d$ 线性。这里复幂均在零谱补零。原真实平面上的结论用[同一空间的耗尽](ramp.md#在原真自由整数面上)取得。

## 周期重复的两次交界

先固定有限横图，$d$ 取正整数。置 $F_s=A^d A_s^{2d} A^d$。其首值 $\lambda_s=\|A^d A_s^d\|^2$ 简单，因为各一步的实角核严格正。$\partial_s\log\lambda_s$ 是沿时间无限周期重复 $2d$ 步原图、$2d$ 步改图时，在改动一步的对数导数向量 $W$ 上对 $2d$ 步求和，每项减去整根 $A_s$ 背景的相应均值。横边半权仍各分给一步两端。可按简单首向量直接求导，也可取 $F_s$ 的高迹与一次插入的比。

取[一道交界面的 $\gamma_j$](interface.md#不同端面上的一步)，其计算只用[点积的跨腿](column.md#段的两个端点)，在所有 $M$ 下仍有
$$
    \sum_{j\ge0}\gamma_j=\partial_s\log c_s,\qquad
    |\gamma_j|\le K M^2(1+j)^{-1-2\eta}.                          \tag{3}
$$
第一段的前 $d$ 步与一道无限交界相比较，每步距离所有不一致的时间步均至少 $d$。由同一跨腿协方差，误差每步至多 $K M^2 d^{-1-2\eta}$。具体地，在两侧截到有限自由时间柱，将全部不一致的步插值，每个点积同另一步点积相距 $k$ 时付 $K(1+k)^{-2-2\eta}$。两端伸至无穷给周期和半柱计算。后 $d$ 步使用反向的交界，$W$ 在时间反射下不变。再由 (3) 补足两端尾，得
$$
       |\partial_s\log\lambda_s-2\partial_s\log c_s|
                                          \le K M^2 d^{-2\eta}.
$$
在 $s=0$ 两个对数均为零，积分得 (1) 上界。下界以两份真空取矩阵元。实 $d$ 向下取整，调整常数即可。特别，对于 $a,b\ge d$，
$$
                    \|A^a A_s^b\|\le c_s e^{K e_d^2}.              \tag{4}
$$

## 一步导数的相对误差

取正整数 $l$，$0\le j\le l$。置
$$
      B=A^l A_s^{j+1} A_s^l,\qquad
      B'=A^l A_s^j\dot A_s A_s^l .
$$
[不同端面上的副本估计](interface.md#不同端面上的一步)可保留空图的精确因子，
$$
       \|B'\otimes B - B\otimes B'\|
                        \le K M l^{-1-\eta}\|B\|^2 .
$$
确实，交替高迹中空图是 $(\operatorname{Tr}(B^*B)^m)^2$，取 $2m$ 次根趋于 $\|B\|^2$。每枚差插入与其它相距至少 $2l$，两腿行和只用原全格二点。第二副本左右各取自己的真空，留下 $c_s(B'-\gamma_j B)$。相对 (4) 代入两次，得
$$
        \|B'-\gamma_j B\|
                    \le K c_s M l^{-1-\eta} e^{K e_l^2}.          \tag{5}
$$
绝不能在用了 $\|B\|\le1$ 后才除以两次真空重叠。

## 与酉导数合并

考虑 $F(s)=c_s^{-1} A^w A_s^z U_s$，令 $n=\lfloor d/2\rfloor$，$l=\lfloor n/2\rfloor$。以 $K_s=\dot U_s U_s^*$，$\mathcal D B=\dot B-[K_s,B]$。对最左边 $n$ 个完整的改动步逐项求导，其余改动步和酉一起求导，得
$$
 \begin{split}
 c_s\dot F(s) U_s^*={}&
   \sum_{j<n} A^w A_s^j(\dot A_s-\gamma_j A_s) A_s^{z-j-1}
       -\left(\sum_{j\ge n}\gamma_j\right) A^w A_s^z \\
   &+ A^w A_s^n \big(K_s A_s^{z-n}+\mathcal D(A_s^{z-n})\big).
 \end{split}
$$
第一行用 (5)，因左右余幂模至多一，再用 (3)、(4)；除以 $c_s$ 后至多
$K(e_d+e_d^2) e^{K e_d^2}$。第二行在 $A_s^n$ 中先取前 $l$ 步和 $A^w$ 配对用 (4)。[两侧热时间的生成元](ramp.md#证明)给
$$
               \|A_s^{n-l} K_s A_s^{z-n}\|\le K e_d .
$$
[复时间差商](interface.md#复时间)在积分前已给
$\|\mathcal D(A_s^{z-n})\|\le K e_d(1+|z|/\Re z)^3$。故积分 $\dot F$ 并用 $F(0)=A^{w+z}$ 便证 (2)。这一步只用混合幂 $A^l A_s^l$，不需控制两种真空的逆密度。
