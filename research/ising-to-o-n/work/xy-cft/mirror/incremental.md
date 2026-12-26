# 每步改变少量强度的正时间乘积

**格点推导，待复核。** 使用[所有尺度共用的真空酉](transport.md)及[在原真自由面上的实现](ramp.md#在原真自由整数面上)。下文以一格为一段，去掉[等长多步](ramp.md)的分段损失。不需要原、新真空有重叠下界。

## 结论

令 $s_j=j/N$，取实际正收缩的有序乘积
$$
                  V_j=A_{s_j} A_{s_{j-1}}\cdots A_{s_1},
                      \qquad V_0=1.
$$
$M$ 是每步耦合表从 $s=0$ 到 $s=1$ 的总绝对变化量。则
$$
                  \boxed{\quad
         \|V_N-U_1 A_0^N\|\le C M N^{-\eta}.\quad}                  \tag{1}
$$
范数在全空间取。这与直接比较两份热时间的指数相同。只需证 $M N^{-\eta}$ 充分小时的结论，其余用两个收缩的差至多二。

## 变化中的能带

记 $L_s=1-A_s$。在 $(0,1]$ 上取光滑二进非负分割 $\phi_b$，$b=1,1/2,\ldots$，支在 $b/2\le x\le2b$，可取同一光滑函数的缩放，最高一项作固定调整。记
$$
        Z_s(F)=\sum_b b^\eta\|\phi_b(L_s)F\| ,
$$
其中 $F$ 为任意算子。$L_s$ 的零谱不计入此量。用 $K_s$ 表示[相对谱分开的生成元](transport.md#只旋转相对能量分开的块)，$\mathcal D B=\dot B-[K_s,B]$。对收缩 $F$，
$$
       \|\phi_b(L_s)K_s F\|+\|(\mathcal D\phi_b(L_s))F\|
                              \le C M (b^\eta+Z_s(F)).               \tag{2}
$$
第二项由[光滑窗的导数界](transport.md#所有热时间)至多 $C M b^\eta$。第一项把 $K_s$ 按 $x+y\asymp d$ 分开，每带至多 $C M d^\eta$。对 $d\le C_0 b$ 直接求和；$C_0$ 足够大时，其余项的右端谱 $y$ 必与 $d$ 可比。在右端插入分割 $\phi_{b'}$，只有有界多个 $b'\asymp d$，反过来每项也只重复有界次，得到第二份代价 $C M Z_s(F)$。同理对整数 $k\ge1$ 有
$$
       \|A_s^k K_s F\|\le C M((1+k)^{-\eta}+Z_s(F)).                  \tag{3}
$$
确实，对 $x+y\asymp d$ 的一带，若 $x\ge c d$ 用 $e^{-ckd}$；其余用右端分割。这一步单独保留零谱作为左端，因此不需要 $Z_s(F)$ 控制零谱。

## 平滑的保持

置
$$
 t_j(b)=\sup_{s_j\le s\le s_{j+1}}\|\phi_b(L_s)V_j\|,
       \qquad z_j=\sum_b b^\eta t_j(b)\qquad(0\le j<N).
$$
在 $s_j$ 处 $V_j=A_{s_j}V_{j-1}$，使 $b$ 带多得 $e^{-b/2}$。在其后参数区间对 $U_s^*\phi_b(L_s)V_j$ 求导，导数等于
$$
          U_s^*(\mathcal D\phi_b(L_s)-\phi_b(L_s)K_s)V_j .
$$
这个次序使生成元取的是输出带，可以直接使用 (2)。所以 $j\ge1$ 时
$$
      t_j(b)\le e^{-b/2}t_{j-1}(b)+C(M/N)(b^\eta+z_j).
$$
$ t_0(b)\le1$。迭代并用 $\sum_b b^a e^{-kb/2}\le C_a(1+k)^{-a}$，得
$$
 z_j\le C(1+j)^{-\eta}
       +\frac{C M}N\sum_{l=1}^j
            \left((1+j-l)^{-2\eta}+(1+j-l)^{-\eta}z_l\right).
$$
因 $2\eta<1$，
$\sum_{l=1}^j(1+j-l)^{-\eta}(1+l)^{-\eta}\le C(1+j)^{1-2\eta}$，
第一种和有同一上界。乘 $(1+j)^\eta$ 后取上确界，右边含未知上确界的系数至多 $C M N^{-\eta}$，可吸收。于是
$$
                        z_j\le C(1+j)^{-\eta}.                       \tag{4}
$$

## 收尾的热时间

在每个 $[s_j,s_{j+1}]$ 上考察
$$
                      F(s)=U_s^* A_s^{N-j} V_j .
$$
各段在端点正好相接，$F(0)=A_0^N$，$F(1)=U_1^*V_N$。由
$$
        F'(s)=U_s^*\left(\mathcal D(A_s^{N-j})-A_s^{N-j}K_s\right)V_j
$$
及热时间导数界、(3)、(4)，其范数至多
$C M ((1+N-j)^{-\eta}+(1+j)^{-\eta})$。按长度 $1/N$ 累加即得 (1)。

## 局部实现的范围

在[真实小窗的几何](local.md#定理)下，取
$$
         N=\left\lfloor\frac{R}{(1+M)\log^2 R}\right\rfloor .
$$
则在 $N\to\infty$ 的范围，整段密度比的对数成本为 $O(N M)=o(R)$，长度 $N=o(R/\log R)$。因此可用[整段移动](slide.md#结论)，由 (1) 直接把[内收缩与酉的证明](local.md#从一份收缩到酉)中的 $\delta$ 换成
$$
             C\big(M N^{-\eta}+R^{-p}\big)
$$
（$p$ 任意固定）。特别对任意 $0\le\theta<\eta/(1+\eta)$，若 $M=O(R^\theta)$，则对某个 $\xi>0$ 能在 $Q_R$ 内用真实酉以 $O(R^{-\xi})$ 的误差实现 $U_1$ 在全部 $P_{u/R}$ 输入上的作用。可取任意 $\xi<(\eta-\theta(1+\eta))/2$。可改变的支撑由中心小窗控制，并未要求各根柱互离。
