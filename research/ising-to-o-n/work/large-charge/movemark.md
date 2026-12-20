# 差方向标记可以移动到增长的壳

取任意有限零场自由铁磁 XY 图。用 $C(T)=Z(T)/Z(0)$ 记整数荷矩，$G_{ij}=C(i-j)$，$K_{ij}=C(2i-2j)$。设 $G_{ab}G_{zb}>0$。在两份物理流上将箭头相加得 $\alpha$，在每点给 $\alpha$ 入出端作独立均匀配对，外腿有标号。取 $W$ 为禁集。

* 用 $s_{ij}$ 记物理源 $(i-j,0)$ 下从 $i$ 到 $j$ 的唯一 $\alpha$ 开迹不碰 $W$ 的概率。端点在 $W$ 时取零。同址的一对外腿也保留，可以配成零长开迹。
* 令 $E_W$ 表示两条 $\alpha$ 开迹均不碰 $W$。用 $\nu_z$ 记[远端标记](twosource.md)的物理源 $(a+z-2b,a-z)$ 下的测度，分母仍是两份物理源均为 $a-b$ 的配分之积。若 $G_{az}=0$，则 $\nu_z=0$，以下假定 $G_{az}>0$。

本页证明
$$
 \boxed{\displaystyle
 \nu_z(E_W)\le G_{az}\frac{G_{zb}}{G_{ab}}
 \left[(s_{ab}s_{zb})^{1/3}+2\sqrt{2(1-s_{az})}\right].}            \tag{1}
$$
也可把整个方括号换成 $s_{ab}^{1/3}+\sqrt{2(1-s_{az})}$。当 $z=a$，删去短腿误差后可直接取 $s_{ab}^{2/3}$。不要求 $z$ 固定，常数不依赖 $W$、体积或三点距离。右端在对独立随机禁集平均后仍成立，只须把各 $s$ 换成相应平均。特别地，在[远端标记 (8)](twosource.md)中连接 $a,z$ 的固定插路可以完全省去。

## 两次使用同一删环展开

写 $U=a-b,V=z-b,B=V-U=z-a$。按[真空删环](../ising-i/trace.md)披露所有碰 $W$ 的 $\alpha$ 闭迹和另一套定向，得到共同的披露测度 $\rho$ 与端点因子 $0\le p_i\le1$。余下的边耦合为 $J^p_{ij}=p_i p_j J_{ij}$，另一套方向在剩余图产生两倍整数背景 $2q$。记 $F_T=Z_{J^p}(q+T)$。其范数和内积满足
$$
 \|F_T\|_2=C(T),\qquad \int p_i p_j F_{i-j} F_0\,d\rho=G_{ij}s_{ij}.
$$
给 $\nu_z$ 做同一删除。两份物理源为 $U+V,-B$，两条开迹的端头仍是 $a,a,b,b$，没有 $z$ 上的开迹端头。故
$$
 G_{ab}^2\nu_z(E_W)=\int (p_a p_b)^2 F_{U+V} F_B\,d\rho .            \tag{2}
$$
这是逐个有限图的等式。删除后不要求 $F_0$ 严格正。

由 $\langle F_B,p_a p_z F_0\rangle=G_{az}s_{az}$，先得
$$
 \|F_B-G_{az}F_0\|_2^2\le 2G_{az}^2(1-s_{az}),\qquad
 \|(1-p_z)F_0\|_2^2\le1-\|p_a p_z F_0\|_2^2\le 2(1-s_{az}).        \tag{3}
$$
由[任意背景的三角式](../switch/background.md)或直接同号交换，逐个披露有
$$
                  F_{U+V}F_0\le F_U F_V .                          \tag{4}
$$
确实，在两份源 $q+U+V,q$ 的差方向有 $a,z$ 两正端和两枚 $b$ 负端。从 $a$ 出发翻转其至 $b$ 的段，不指定 $b$ 处的末端标签。反向从 $a$ 的反号腿出发恢复，给出源 $q+V,q+U$ 的一部分。未带背景时同样有 $\|F_{U+V}\|_2\le G_{ab}G_{zb}$。

在 (2) 用 $G_{az}p_z F_0$ 代替 $F_B$，由 (3) 和 Cauchy–Schwarz 付出的绝对误差至多 $2\sqrt{2(1-s_{az})}G_{az}G_{ab}G_{zb}$。余项用 (4)，
$$
 (p_a p_b)^2 p_z F_{U+V} F_0
 \le (F_{U+V}^2)^{1/3}(p_a p_b F_U F_0)^{1/3}
                            (p_z p_b F_V F_0)^{1/3}.
$$
Hölder 即给 (1)。若只用 $G_{az}F_0$ 代换，误差减半，余项将末个括号换成 $(F_V F_0)^{1/3}$，用 $\int F_V F_0\le G_{zb}$ 即得第二种界。若 $z=a$ 则 $B=0$，直接用 (4) 即可。随机禁集用 Hölder 及平方根的凹性。

## 按比例选择壳

以三维最近邻临界 XY 的自由态为例。记 $Q_r=\{|x|_\infty\le r\}$，$X_r=\sum_{Q_r}G_{0x}$，$A_r=X_r/r^3$。令 $a=0$，$l\le |z|_\infty<2l$。取一串公比至少二的旧半径 $r\ge D l$，$D\ge32$，在 $r/4\le |w|_\infty\le4r$ 内按至多 $t/X_r$ 的边缘概率投放标记，$0<t\le1$。以下 $s$ 为对标记平均后的生存率。假设 $G_{az}\ge c A_l$，$G_{zb}\le C G_{ab}$。由[单访公式](../ising-i/trace.md)及[滑动上界](../infrared/scale.md) $A_r/A_l\lesssim l/r$，
$$
 1-s_{az}\le \sum_{r}\frac{t}{X_r G_{az}}
       \sum_{r/4\le|w|_\infty\le4r}G_{aw}G_{wz}
   \le C' t\sum_r A_r/A_l\le C''t/D .                            \tag{5}
$$
第一步可先在自由盒做，固定位置后取热力学极限，按上极限解释。估计 $G_{aw},G_{wz}\le C A_r$ 只用距离至少 $r/8$ 和位置比较。若对整个 $l$ 壳都有上述比较，则 (1) 给出
$$
 \boxed{\displaystyle
 X_l^{-1}\sum_{l\le|z|_\infty<2l}\mathbb E_W\nu_z(E_W)
 \le C\big(s_{ab}^{1/3}+\sqrt{t/D}\big).}                         \tag{6}
$$
两个常数只依赖比较常数与固定模型。若 $G_{az}$ 无下界，(6) 仍然成立。事实上只对 $G_{az}(1-s_{az})$ 用 (5) 首行得到 $O(t A_l/D)$ 的上界，再用 $G_{az}\le C A_l$ 即可。若 $G_{zb}/G_{ab}$ 也未知，右端再乘该比值在壳上的上确界。两式均允许 $l$ 与最小旧半径一同增大。

该界只控制带差方向标记的生存质量。要传回两份独立单荷，还需在同一尺度上反控标记后的质量损失。(6) 没有假定或证明这一反向控制。
