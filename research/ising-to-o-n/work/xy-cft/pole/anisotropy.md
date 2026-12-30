# 不用守恒流的中性偶严格谱隙

**条件定理，研究推导待复核。** 取三维最近邻零场自由 XY 在 $\beta_\chi$ 的非零全格距磁场极限 W，假设全部分离磁核共形，且纯磁径向空间每个有界能量带有限维。最后一项例如由[标准柱曲率界](../stress/volume.md)推出。记 $h=\Delta$，$q=2h$，$y=D_2=q+\alpha$，于是 $1<q<y<3/2$，见[三半端点](../endpoint/coincidence.md)。在磁场生成的荷零、内部反射偶空间 $\mathcal H_{0,+}$ 内，
$$
               \boxed{\quad
           \inf\sigma(D|_{\mathcal H_{0,+}\ominus\mathbb C\Omega})>y.
                      \quad}                                        \tag{1}
$$
不要求可见内部流或可见应力。这里从两种实重叠先提取同号磁对的最低层，再仿照[跨副本二阶平移](../surface/second.md)对单层磁腿求导。

取普通磁场 $Z$ 和[真二荷](harmonic.md) $Y$，二点分别为 $|x|^{-q}$ 和 $|x|^{-2y}$。各自的实色单位为
$$
   X=\frac{Z+\bar Z}{\sqrt2},\quad V=\frac{Z-\bar Z}{\mathrm i\sqrt2},
   \qquad A=\frac{Y+\bar Y}{\sqrt2},\quad I=\frac{Y-\bar Y}{\mathrm i\sqrt2}.
$$
相位按 $\langle \bar Y(\infty)Z(0)Z(e_1)\rangle=\kappa>0$ 选定，写 $c=\kappa/\sqrt2$。故 $A X X,\ I X V,\ A V V$ 的三点系数依次为 $c,c,-c$。

## 两种重叠和两个插入

反设 (1) 失败。由[中性底界](../endpoint/parity.md#中性底界)与能带有限维，能量 $y$ 有一枚单位中性偶态。沿用[实投影的两个端](gap.md#正锥的两个端)到[小剂量等式 (2)](gap.md#任意符号的小剂量)的论证。这一段未使用内部流。
它给某个实的能量 $y$ 中性偶单位标量 $E$。记
$$
       L_v=(v\otimes\Omega-\Omega\otimes v)/\sqrt2,\qquad v=A,E .
$$
在 $0,\infty$ 之间有
$$
     \langle L_A;\Phi;L_A\rangle=\langle L_E;\Phi;L_E\rangle          \tag{2}
$$
对一切分离的 $Q_\pm=\Re(Z\otimes Z^{\pm})$ 乘积成立，这里 $Z^+=Z,\ Z^-=\bar Z$。确实所引等式要求两种个数各为偶。总数奇时任一层反号使两边均为零，个数同奇时共同内部旋转 $\pi/2$ 也使两边均为零。故亦允许 $X\otimes X$ 与 $V\otimes V$ 的任意乘积。

在 (2) 中还可加入以下互隔的插入，每种都可与其它插入同用。
$$
 \begin{aligned}
    &A\otimes1+1\otimes A,\qquad I\otimes I ,\\
    &(H:\nabla^2 X)\otimes X+X\otimes(H:\nabla^2 X),\\
    &(H:\nabla^2 V)\otimes V+V\otimes(H:\nabla^2 V)
 \end{aligned}                                                       \tag{3}
$$
其中 $H$ 为任意实对称无迹阵。说明各步，令 $x_\pm=x\pm r n$，$n$ 为单位向量。当 $r\downarrow0$，
$$
  (2r)^{q-\alpha}Q_+(x_-)Q_-(x_+)
             \longrightarrow \tfrac{c}{2}(A\otimes1+1\otimes A)(x).
$$
每项总有一层是同号对，除以 $(2r)^\alpha$ 给 $\kappa Y$ 或其共轭，另一层为反号对，乘 $(2r)^q$ 给真空。又
$$
  (2r)^{-2\alpha}(X\otimes X)(x_-)(V\otimes V)(x_+)
                               \longrightarrow c^2(I\otimes I)(x).
$$
在每一层，除同号对外只有反号的交换奇部，它在尺度幂 $2-q>\alpha$ 以前为零，因为只有奇自旋，初级或后裔能量至少二。以上都是小球径向强极限；与其余分离点及两个端同时读时用[有限次展开](gap.md#有限次能量展开的使用)。若需多枚新态，正是该文在有限能带下的加速模板，逐处取极限时外向量均有界。

最后用球面概率平均
$$
     r^{y-2}\int (H:nn^t) A(x+r n)X(x)\,d\omega(n)
              \longrightarrow
               \frac{c\,y(y+2)}{15q(q+2)}\,H:\nabla^2 X(x).
$$
把 $X$ 换作 $V$ 时系数反号。事实上自旋二、能量至多 $h+2<3$ 的奇荷只有磁底态无迹二阶平移。自旋非零初级及后裔要到三，标量初级至少升二阶，荷三谱底至少 $3h>h$。这一极限在一枚外腿上按三点式逐项展开即可定系数，和[二阶角投影 (6)](../surface/second.md#再碰一次只取自旋二)相同。将 (3) 的首项与 $X\otimes X$、$V\otimes V$ 分别作此碰撞，便得最后两项。这里没有使用 $E$ 能在两枚普通磁腿上测出。

## 一个微分恒等式

单层取分离词 $W(u)=X(u)R$ 或 $V(u)R$，其中 $R$ 是若干 $X,V,I$ 在其它固定位置的乘积。在 $g(u)=\langle W(u)\rangle\ne0$ 的开集内定义
$$
 \begin{aligned}
   f_v(u)&=\langle v(0)W(u)v(\infty)\rangle/g(u),\\
   a_v(u)&=\langle v(0)W(u)\rangle/g(u),\qquad
   b_v(u)=\langle W(u)v(\infty)\rangle/g(u).
 \end{aligned}
$$
在 $L_v$ 两端插入 $W(u)\otimes W(t)$，乘 $2/(g(u)g(t))$ 后得
$$
       K_v(u,t)=f_v(u)+f_v(t)-a_v(u)b_v(t)-a_v(t)b_v(u).
$$
按 (2) 和 (3)，$K_A-K_E$ 在 $u=t$ 处为零。因两变量对称，两个一阶导数也为零。分别求一个变量的无迹 Hessian 再令 $t=u$，仍为零。这里分母的导数只碰到已经为零的项，分子的两份同阶导数相加正是 (3)。在对角线上再共同求导，得混合二阶导数的无迹部也为零，即
$$
       \boxed{\quad
       (\nabla a_A\odot\nabla b_A)_{\rm tf}
                     =(\nabla a_E\odot\nabla b_E)_{\rm tf}.
                \quad}                                              \tag{4}
$$
$\odot$ 表对称积，下标表示去迹。固定任一非零实向量 $n$，映射 $w\mapsto (n\odot w)_{\rm tf}$ 单射，由取 $n$ 为第一轴即知。

先令 $W(u)=X(u)X(z)$。因共形三点式，
$$
   b_v=c_v |u-z|^y,\qquad
   a_v=c_v\frac{|u-z|^y}{|u|^y|z|^y},\qquad c_A=c ,
$$
$c_E$ 为 $E X X$ 系数。取 $u$ 靠近零，两个几何系数的梯度都非零。由 (4) 得 $c_E^2=c^2$。改变 $E$ 的符号，可令 $c_E=c$，从而 $E V V$ 也有系数 $c$。

## 独立改变两色的位置

现取 $W=X(u)V(w) I(z)$，三处互异。此时
$$
              g=c\frac{|u-w|^\alpha}{|u-z|^y |w-z|^y}>0.
$$
固定 $w,z\ne0$，在 $u=r n$ 有
$$
       r^{y+1}\nabla_u a_A,\quad r^{y+1}\nabla_u a_E
                            \longrightarrow -yc\, n .
$$
确实 $A X$ 与 $E X$ 的最低项都是 $c r^{-y}X$，分母光滑且在零非零。两个 $b$ 自身及其梯度在此光滑。用 (4) 得
$\nabla_u b_A=\nabla_u b_E$ 在 $u=0$ 成立。类似地 $w\to0$ 时由 $A V$ 和 $E V$ 的最低项系数相反，有 $\nabla_w b_A=-\nabla_w b_E$ 在 $w=0$ 成立。最低项的求导由小球径向展开得到，先用固定正缓冲，再由磁场单重及能带有限维取得余项与一次导数的小量。

两个 $b$ 只含无穷远端，因而平移不变。这两条等式实际在任意分离位置都成立。于是 $b_A-b_E$ 只依赖 $w-z$，$b_A+b_E$ 只依赖 $u-z$。由同时旋转不变及齐次次数 $y$，
$$
                    b_A=c_1 |u-z|^y+c_2 |w-z|^y .
$$
令 $u\to z$，$I(z)X(u)$ 的最低项是 $c |u-z|^{-y} V(z)$。因此 $b_A\to -c|w-z|^y$。令 $w\to z$ 则有 $b_A\to c|u-z|^y$。故
$$
                  b_A=c\big(|u-z|^y-|w-z|^y\big).                  \tag{5}
$$

## 二荷背景下的正谱

置 $z=0$，记
$$
      F(u,w)=\langle \bar Y(0) Z(u)\bar Z(w)Y(\infty)\rangle .
$$
把 $g b_A$ 按实色定义展开。电荷守恒要求两个二荷反号，两个一荷也反号，故
$$
  g b_A=\tfrac12(F(w,u)-F(u,w)),\qquad
  F(u,w)-F(w,u)=\kappa^2 |u-w|^\alpha
                            \big(|u|^{-y}-|w|^{-y}\big).             \tag{6}
$$
固定 $w=e_1$，$u=r n$，$0<r<1$。对 $n$ 作球面平均等价于只留径向传播的标量部分。反射正性使每个能级的系数非负。具体地，第一项是内词 $\bar Y(0)Z(r n)$ 与它的反演外词的传播，乘回伸缩单位后有
$$
      \int F(rn,e_1)\,d\omega(n)
          =r^{-y-h}\sum_\lambda p_\lambda r^\lambda ,
                     \quad p_\lambda\ge0,\quad p_h=\kappa^2 .
$$
可先把内词放在固定半径 $r_0<1$，用旋转平均投影到标量和能量 $\lambda$，平方范数乘正的 $r_0$ 幂即为系数，对 $r<r_0^2$ 足够。反向项的内词是 $\bar Y(0)\bar Z(r n)$，能量至少 $L_3\ge 2y-h$，由[荷凸性](../convex.md)得到。故反向项球平均为 $O(r^\alpha)$。

(6) 左边球平均减去 $\kappa^2 r^{-y}$ 后下极限非负。右边同样处理后却趋于 $-\kappa^2$，因为
$\int |r n-e_1|^\alpha\,d\omega(n)=1+O(r^2)$ 且 $y<2$。这一矛盾证明 (1)。

因此[热响应的小量](heat-capacity.md)的前提中可删去 $B_J>0$，其余前提照旧。这里的二阶角投影和三点式用了共形性，尚未给出单凭全格距极限 W 的中性严格分离。
