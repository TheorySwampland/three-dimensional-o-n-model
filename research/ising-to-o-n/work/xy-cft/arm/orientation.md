# 放开镜面约束后的定向比较与二荷截断

**研究推导，待复核。** 在[正场电流谱](stiffness.md)的平面估计中，磁化平方可降至相邻两点的同号荷。有限图的关键是比较同一张重图上的两套定向，一套在镜面各点要求平衡，另一套放开此约束。两者都允许场腿。

## 单图的开放概率

取有限无向重图，边副本有编号。将点分成内部 $D$、镜面 $S$ 和场端 $B$，无须对 $S$ 的形状作假设。记 $\alpha$ 为只在 $D$ 要求出入平衡的均匀定向，$\eta$ 为在 $D\cup S$ 要求出入平衡的均匀定向。假定可行。对每种定向，在要求平衡的点独立均匀配对入出半边，其余点不配对。对一枚内部副本 $e=uv$，写 $p^\alpha_e,p^\eta_e$ 为该副本在开迹上的概率。则
$$
                   \boxed{\quad p^\alpha_e\ge p^\eta_e .\quad}        \tag{1}
$$

删去 $e$。对 $a=\alpha,\eta$，写 $N^a(P)$ 为按对应平衡条件、另在 $u,v$ 指定净出量 $P$ 的定向数，点名表示单位荷。则
$$
            p^a_e=\frac{N^a(u+v)}{N^a(u-v)} .
$$
确实在两枚端口加标记腿，方位相反时允许它们直接互配或各接至外部，方位相同时只能各接至外部。将其中一段反向给两种各接至外部的保权双射。固定标记腿方向后，局部配对数只依赖度数。亦见[触面迹的端点计数](../../infrared/sharpness/terminal.md#三条内腿的计数)。

现在比较 $N^\alpha(u+v)N^\eta(u-v)$ 和 $N^\alpha(u-v)N^\eta(u+v)$。取两套定向相同的副本放到红层，相反的放到蓝层，**两层都保留 $\eta$ 的方向**。只把两层的 $S$ 对应点粘合，其余点分开。此操作可逆。固定红蓝划分后，在 $D$ 上红层的净出量是两套净出量之和的一半，蓝层是 $\eta$ 减 $\alpha$ 后的一半。粘合点的平衡恰好就是 $\eta$ 的镜面条件，$B$ 两层各自自由。于是两个乘积在此划分上的贡献分别为新图上净出量
$$
                       u_{\rm 红}-v_{\rm 蓝},
                 \qquad u_{\rm 红}+v_{\rm 蓝}
$$
的定向数。仍用两枚标记腿的直接互配与各接外部的比较，前者至少为后者。对划分求和给 (1)。这一步只比较单副本概率，未假设两整套开迹有包含耦合。

## 折叠一份物理图

取关于过格点的平面 $S$ 对称的有限自由 XY 图，非负纵场亦镜面对称，左右两半除 $S$ 外无直连。按[单份镜面折叠](../../sector/fold.md#有限图的折叠参数)展开整数流。把场也当作与固定零角相连的有编号边，面内边和面上场均平分给两侧。折叠后保留重数，$\eta$ 保持两半原定向，$\alpha$ 将左半反向。给定重数，两套定向相互独立，正是上节的两种条件。面上原自旋只积分一次，故只有 $\eta$ 在面上需要平衡。固定角场端均不要求平衡。

用 $\bar v$ 表右点 $v$ 的镜像，记
$$
        C_{ij}=\langle z_i\bar z_j\rangle_h,\quad
        M_{ij}=\langle z_i z_j\rangle_h,\quad
        K_{ij}=\langle Y_iY_j\rangle_h,\qquad C-M=2K .
$$
对右半内部边 $uv$，求和遍历这条底边的全部折叠副本。有
$$
 \boxed{\begin{aligned}
       \mathbb E\sum_{e\in uv}p^\alpha_e &= 2J_{uv} C_{u\bar v},\\
       \mathbb E\sum_{e\in uv}p^\eta_e  &= 2J_{uv} M_{u\bar v},\\
       \mathbb E\sum_{e\in uv}p^\alpha_e p^\eta_e &= 2J_{uv} M_{uv}.
 \end{aligned}}                                                       \tag{2}
$$
删除指定副本，从边级数付 $J_{uv}/2$，两个定向数各为 $2N^a(u-v)$。乘入 $p^a_e$ 时把相应的 $N^a(u-v)$ 换为 $N^a(u+v)$。右、左两侧的物理净荷分别为 $(\eta+\alpha)/2$、$(\eta-\alpha)/2$，恰给这三个读数。没有遗失原先不可行重数上的贡献，因为任一同号定向数至多为相应异号定向数。

由 $(p^\alpha_e)^2\le p^\alpha_e-p^\eta_e+p^\alpha_e p^\eta_e$ 有
$$
          \mathbb E\sum_{e\in uv}(p^\alpha_e)^2
               \le 2J_{uv}\,[2K_{u\bar v}+ M_{uv}].                 \tag{3}
$$
不直接放大为一阶概率，保留了镜像距离上的横向核及原边上的同号项。

## 角流面和

三维最近邻，关于时间零层折叠，右半内部时间边 $uv$ 起点为 $(t,0)$、$t\ge1$。内部边的相位 Hessian 是整数流协方差，记 $L$。则
$$
 \sum_{z}\big|L(uv,f_0(z))+L(uv,f_{-1}(z))\big|
               \le 2\beta[2K_{u\bar v}+M_{uv}],                     \tag{4}
$$
$f_l(z)$ 是从 $(l,z)$ 到 $(l+1,z)$ 的边。确实沿用[相邻两层的绝对和 (7)](../../infrared/sharpness/terminal.md#相邻两层的绝对和)。折叠 $\alpha$ 流在内部边是两个镜像位置的向前流之和，在接缝边是两枚面邻边的向前流之和。对乘积取物理期望，镜面对称给 (4) 绝对值内表达式的两倍。给定折叠重数后，把镜面与场端均视为不配对的外点，所引文的[逐副本定向估计 (1)](../../infrared/sharpness/terminal.md#单图上的界)适用。对一枚内部副本，遍历全部接缝副本后的绝对和至多 $2(p^\alpha_e)^2$，因为这只计了外端中的一部分。再用 (3)。

取全格自由极限、齐次 $h>0$，$U(h)=M_{0,e_1}$。对时间边的核 $L_{11}$，令 $c_t(v)$ 是第 $t$ 层的横向 Fourier 变换。由反射正性 $c_t(v),c_{t+1}(v)\ge0$，故不必先用空间差分把两层分开，直接有
$$
       0\le c_t(v)\le c_t(v)+c_{t+1}(v)
             \le 2\beta [G((2t+1)e_1)+U(h)],\qquad t\ge1.           \tag{5}
$$
这里 $G$ 是零场点积。对正场的横向核用了 $2K_h\le G$。也可只先对有限个 $z$ 取极限，(4) 随后由绝对和传到整面。

## 在临界谱中的改进

取 $\beta_\chi$。若 $G(x)\le C(1+|x|)^{-1-\eta}$，$0<\eta<1/2$，则
$$
 \boxed{\quad
    \|\widehat L^{(h)}(k)\|\le C\left[
         |k|^\eta +U(h)^{\eta/(1+\eta)}+(hM(h))^{\eta/(2+\eta)}
                        \right].
 \quad}                                                            \tag{6}
$$
在[截尾后吸收](stiffness.md#截尾后吸收)中，改取 $p_*=\max\{U(h)^{1/(1+\eta)},(hM(h))^{1/(2+\eta)}\}$。唯一用到原面和的短时间部分，按 (5) 改付 $C_H p^\eta+C D U(h)/p\le C_{H,D}p^\eta$，其余证明不变。

固定 $2<\kappa<(1+\eta)/\eta$ 使 $U(h)\le C M(h)^\kappa$。无条件可由[正场二荷的严格幂降](../amplitude/source.md#结论)取某个这样的 $\kappa$。有非零全格距极限时可由[磁化单位的二荷上界](../amplitude/natural.md#去掉对数)取每个 $\kappa<D_2/\Delta$。置
$$
  a_0=\frac{\kappa\eta}{1+\eta},\quad
  b=\frac{\eta}{4-\eta-a_0(2-\eta)},\qquad
  a=a_0 b,\qquad \delta=\frac{3a}{2-a}.
$$
则 $M(h)\le C h^b$，$\rho(h)\le C h^a$，$\mathcal T_R\le C R^{1-\delta}$。事实上 (6) 给 $\rho\lesssim M^{a_0}+(hM)^{\eta/(2+\eta)}$。按[行和与柱体](stiffness.md#由行和返回柱体)的 $\chi=M/h\lesssim(\rho/(hM))^{1-\eta/2}$，两项分别给 $M\lesssim h^b$ 或 $M\lesssim h^{\eta/2}$。因 $a_0<1$ 有 $b<\eta/2$ 及 $(1+b)\eta/(2+\eta)\ge a$。最后用同一单频估计。这些幂次仍未给出柱曲率的常数界。
