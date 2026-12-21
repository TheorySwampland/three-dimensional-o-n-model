# 任意有限分量的相对三腿下界与严格单访

**研究推导，待复核。** 有限图上取零场铁磁 $O(N)$，$N\ge2$ 为整数，单位球面均匀先验，作用 $\sum_{i<j} J_{ij}s_i\cdot s_j$，有限 $J_{ij}\ge0$。先用单分量核 $G_{ij}=\mathbb E X_i X_j$，$X,Y$ 是两正交分量，$X_f=\sum f_iX_i$。一切公式允许标签重合。

## 三条相同的场腿与一条任意远的探针

对 $f,h\ge0$，有
$$
 \boxed{\qquad
 R(f,h):=-\frac13\kappa(X_f,X_h,X_h,X_h)
       \ \ge\ \frac{2N}{N+2}\sum_i h_i G_{fi}G_{hi}^{\,2}.
 \qquad}                                                             \tag{1}
$$
特别地，若 $h\ne0$ 且 $h_*=\min_{h_i>0}h_i$，则
$$
 R(f,h)\ge \frac{2h_*^2}{N(N+2)}G_{fh}.
$$
最后一步仅用 $G_{hi}\ge h_i/N$。对 $h$ 为单点时两式取等。若 $f$ 也取 $h$，(1) 回到[同窗三腿下界](../../dimer-hit/rigidity.md#三条同窗腿的增强)。对支撑远离 $h$ 的 $f$，这里将右端的 $G_{fh}$ 保留为一次幂。

仍用该文的四线性式
$$
 W_{ab|cd}=\mathbb E X_a X_bY_cY_d,\quad
 U(ab|cd)=G_{ab}G_{cd}-W_{ab|cd},\quad
 D(ab;cd)=U(ac|bd)+U(ad|bc).
$$
点名兼作单位测试。固定非负的 $a,b$ 后，$D(ab;\cdot,\cdot)$ 为实半正定式，见[两交叉配对](../../continuity/cut.md#两个交叉配对)。由[单点钉扎](../../dimer-hit/rigidity.md#有限图上的严格下界)，
$$
 W_{fi|hi}\le\frac N{N+2}G_{fi}G_{hi}.
$$
用 $|s_i|^2=1$ 及旋转不变性得到
$G_{fh}=N W_{fh|ii}+2W_{fi|hi}$。于是
$$
 \begin{aligned}
 D(fi;hi)
   &=G_{fi}G_{hi}-\frac{N-2}{N}W_{fi|hi}
     \ge\frac4{N+2}G_{fi}G_{hi},\\
 D(fi;ii)&=\frac4{N(N+2)}G_{fi}.
 \end{aligned}
$$
最后一式将上一行的等式取 $h=i$ 并用 $W_{fi|ii}=G_{fi}/(N+2)$。对固定 $f,i$ 取两列 $h,i$ 作 Cauchy–Schwarz，得
$$
 U(fh|ih)=\tfrac12 D(fi;hh)\ge\frac{2N}{N+2}G_{fi}G_{hi}^2 .
$$
$G_{fi}=0$ 时只用半正定性。乘 $h_i$ 求和即得 (1)，因为三种配对在 $fh|hh$ 上给相同的值。

### 两个探针都可以在场外

上面推导的中间项还可取 $f=j$，再对调 $i,j$。因此矩阵 $U(ih|jh)$ 满足**逐项**比较
$$
 \boxed{\quad
  U(ih|jh)\ \ge\ \frac{2N}{N+2}G_{ij}
                  \max\{G_{ih}^2,G_{jh}^2\}.
 \quad}                                                             \tag{1a}
$$
左边也是一个半正定核。右边的逐项下界可乘任意非负的两条测试腿，不声称相减后仍半正定。特别，若 $G_{fh}>0$，以 $\pi_i=f_iG_{ih}/G_{fh}$ 为概率，则有
$$
 \frac{U(fh|fh)}{G_{fh}^2}
   \ge\frac{2N}{N+2}\sum_{i,j}\pi_i\pi_j G_{ij}.
$$
它保留了探针内部的非对角相关。因而只要探针的响应权有固定部分集中在 $G_{ij}$ 一致离开零的区域，所测的相对四腿损失便一致为正。取 $i=j$、$h=i$ 时 (1a) 等号成立。

## 全部奇阶响应与场幅

令 $\chi=G_{hh}$，$D_h=R(h,h)$，$m_f(t)=\mathbb E_{th} X_f$，场沿 $X$。取 $G_{fh}>0$，写
$$
 A=\frac{2N}{N+2}\,\frac{\sum_i h_iG_{fi}G_{hi}^2}{G_{fh}} .
$$
由[逐点极点式 (3)](../../dimer-hit/relative-probe.md#证明和全部奇阶导数)，有支于 $[0,\sqrt{D_h}]$ 的概率 $\rho$，满足
$$
 \frac{m_f(t)}{tG_{fh}}=\int\frac{d\rho(y)}{1+t^2 y/2},
 \qquad \int y\,d\rho(y)=\frac{R(f,h)}{G_{fh}}\ge A.
$$
零坐标用正场逼近，$f$ 不限于场的支撑，$t=0$ 处连续延拓。因此 $k\ge1$ 时
$$
 \frac{(-1)^k\kappa(X_f,\underbrace{X_h,\dots,X_h}_{2k+1})}
            {(2k+1)!\,G_{fh}}\ge (A/2)^k,\qquad
 1-\frac{m_f(t)}{tG_{fh}}\ge \frac{t^2 A}{2+t^2\sqrt{D_h}} .           \tag{2}
$$
前式是矩的 Jensen 下界，后式积分 $t^2y/(2+t^2 y)$ 得到。与[相对响应上界](../../dimer-hit/relative-probe.md)合用给出相对误差的双边控制，尺度是否一致取决于 $A$ 与 $\sqrt{D_h}$ 的比值。

## 严格单访

换用点积核 $g=NG$。取图上一点 $a$，$d$ 为其正耦合度数，$d>0$。将 $a$ 删除后在余图取 $h_i=J_{ia}$，$\chi,D_h,G$ 在本节均读**删除后自由图**。$f\ge0$ 且 $f_a=0$。在全图取[球面普通开链](../../large-charge/universalwire.md#记号与结论)，用点积归一化，即端点 $i,j$ 的总质量为 $g_{ij}$，按 $f_if_j$ 混合。$P_a$ 为该测度中开链访问 $a$ 的质量。则
$$
 \boxed{\quad
 P_a\le (1-\delta_a)g_{fa}^{\,2},\qquad
 \delta_a=\frac{2}{(N+2)d(1+\sqrt{D_h}/2)^2}
      \ \ge\
      \frac{2}{(N+2)d(1+\|h\|_1^2/(2N))^2}.
 \quad}                                                              \tag{3}
$$
这给出[XY 严格单点损失](../../ising-i/pin.md)的球面版本，不需要假设正边强有统一下界。末步用 $0\le D_h\le\chi^2$ 及 $\chi\le\|h\|_1^2/N$。孤立点的命中质量为零。

给定 $s_a=e_1$，余图恰有实场 $h$，记 $T_t=\mathbb E_{th}Y_f^2$，$C_t=\operatorname{Var}_{th}(X_f)$。由[普通一访式 (1)](../../large-charge/universalwire.md#记号与结论)及[钉住单点](../../dimer-hit/pin.md#单点条件均值和剩余项)，
$$
 P_a=N(N+2)\mathbb E_{\rm full}[X_f X_a Y_f Y_a]
     =g_{ff}-N T_1
     =m_f(1)^2-(T_1-C_1),\qquad m_f(1)=g_{fa}.
$$
用[平面荷的极点表示 (1)](../../dimer-hit/cubic/charge-pole.md#结论)，对 $z\ge0$，
$$
 B_f(z)=\frac{T_{\sqrt{2z}}-C_{\sqrt{2z}}}{2z}
       \ \ge\ (1+z\sqrt{D_h})^{-2}B_f(0).
$$
确实各项都是 $(s+z)^{-2}$ 对正测度的积分，$s^{-1}\le\sqrt{D_h}$。先取 $h$ 处处正，后由有限图解析性去掉这个要求。直接作二阶展开得
$$
 B_f(0)=U(fh|fh)\ge\frac2{N+2}\sum_i h_i^2G_{fi}^2
                   \ge\frac{2G_{fh}^2}{(N+2)d},
$$
这里用[四腿超可加 (3a)](../../dimer-hit/rigidity.md#有限图上的严格下界)。取 $z=1/2$，再用 $m_f(1)\le G_{fh}$，即可证明 (3)。这一步取的是与 (2) 不同的谱测度。

同样的极点式以 $h$ 本身取为测试时，$T_1(h)-C_1(h)=\int (s+1/2)^{-2}\,d\#(s)\le D_h$，其中 $\#$ 对根按重数计数。将 (2) 的谱表示微分，得
$$
 m_f(1)-m'_f(1)\ge R(f,h)/(1+\sqrt{D_h}/2)^2 .
$$
它是 $T_1-C_1$ 在 $f,h$ 上的极化值，因整体旋转给 $T_1(f,h)=m_f(1)$。故还可在 (3) 中把 $\delta_a$ 增至它与
$$
 \frac{A^2}{D_h(1+\sqrt{D_h}/2)^4}
$$
的较大者。该读数只在 $g_{fa}>0$ 时需要。另由 (1a) 在同一个 $B_f(0)$ 上的下界，$\delta_a$ 还可与下式取较大者，
$$
 \frac{2N}{(N+2)(1+\sqrt{D_h}/2)^2}\sum_{i,j}\pi_i\pi_j G_{ij}.
$$
因此也可用探针端的集中代替对所有入射点计数。

## 适用范围

以上不使用随增边的点积单调性。对 [XY 稀疏出口比较](return.md#稀疏出口的常数一比较)，可直接代入 (3) 的常数。在一般分量，普通命中同样能用 (3) 对删除集内各点求和。要把这种命中上界变成同常数的自由图方差比较，尚需处理避开事件中删去割边对配分比的影响。对于不断扩大的磁窗，(1) 右边的 $G_{hi}^2$ 仍可随尺度趋零。这些不等式未证明三维临界非高斯性。
