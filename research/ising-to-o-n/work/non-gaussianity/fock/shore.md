# 当起窗也向首达面移动

**研究推导，待复核。** 采用[真首达与同胞面端](../frame/face.md)的三维最近邻零场球面、固定有限整数 $N\ge3$、偶周期磁化率端点 $\beta_*$、W、$3/2<\rho<2$ 宽二荷纪录和共同磁链子列。先在原温度取周期热力学极限，再送格距，最后才缩短各个宏观距离。这里比较同一张面窗从负侧趋近零面时的总向量和按首达位置拆开的向量。

## 两个距离

在时间零层固定方片 $Q=[-1,1)^2$，$D$ 遍历其中边长为 $r$ 的二进小方片。$f$ 为非负光滑概率窗，紧支在 $Q$ 内部，$\phi$ 为支在 $(1,2)$ 内的非负光滑概率密度。取
$$
   w_\epsilon(z_1,z')=\epsilon^{-1}\phi(-z_1/\epsilon)f(z'),
          \qquad k_D=f\mathbf1_D,\qquad 0<\epsilon,r<1/8 .
$$
在[奇指标的半柱向量](../frame/face.md#保留单轴奇指标)中，记 $W^\epsilon$ 为起窗 $w_\epsilon$ 的整个向量，$W^\epsilon_D$ 限制真实首次入点在 $D$，$P_D$ 从零面直接放入 $k_D$，$P=\sum_D P_D$。取
$$
  F_R(r,\epsilon)=\sum_D\langle W^\epsilon_D,P_D\rangle,\quad
       Z(r)=\int_{|v|\le r}G((0,v))\,d^2v,\quad
       A(\epsilon)=1+\int_\epsilon^1\sqrt{\Phi(l)}\,\frac{dl}{l^2}.
$$
$\alpha\widehat G(\xi)=1/\psi(|\xi|^2),\ \Phi(l)=1/\psi(l^{-2})$。按[同胞面端 (2)](../frame/face.md#一张格面的终窗)，$\lim_R\sum_D\|P_D\|^2\asymp Z(r)\gtrsim\Phi(r)/r$，下界可只取 $f$ 有固定正底的方片。$Z$ 在固定倍率下可比，且 $Z(r)\lesssim r^{2-\rho}$。

对一切充分小的 $r$ 有
$$
   \boxed{\begin{aligned}
      c Z(r)-C Z(\epsilon)
           &\le \liminf_R F_R(r,\epsilon)
            \le \limsup_R F_R(r,\epsilon)
                   \le C\sqrt{\Phi(r)}\, A(\epsilon),\\
      \lim_R\|W^\epsilon-P\|^2&\le C Z(\epsilon).
   \end{aligned}}                                                   \tag{1}
$$
各常数不读 $r,\epsilon$。例如 $G(t)\asymp t^{-\lambda}$ 在小距离成立且 $1<\lambda<2$ 时，$\Phi(r)\asymp r^{3-\lambda}$，故
$$
             \limsup_R F_R(r,\epsilon)/Z(r)
                      \lesssim (r/\epsilon)^{(\lambda-1)/2}.
$$
当 $\epsilon/r$ 充分小时，该比值反有与两距离无关的正下界。

## 宽度一致的单侧杀死估计

沿用[单侧杀死率 (3)](../continuation/first.md#依赖距离的单侧杀死率)，取小盒中心 $c$ 在面上，杀死率 $v_c$ 的起作用距离为 $d$，$a=\Phi(d)$。则有
$$
                 \sup_{|z-c|\le d/2}G_{v_c}w_\epsilon(z)
                              \lesssim\sqrt a\,A(\epsilon).          \tag{2}
$$
为证，记 $X_s$ 是特征指数 $\psi(|\xi|^2)$ 的参考过程，含可能的死亡。用所引证明中的存活估计，对 $t\le T_0$ 有
$$
      \mathbb E_z\exp\!\left(-\int_0^{t/2}v_c(X_s)\,ds\right)
                                \lesssim\sqrt{a/t}
$$
仅在过程仍存活时计入。自 $t/2$ 起去掉势，末时刻只计第一坐标。令 $p_s$ 为未加势的一维边缘转移密度。傅里叶反演给
$$
 \left\|p_{t/2} * \big(\epsilon^{-1}\phi(-\,\cdot\,/\epsilon)\big)
                  \right\|_\infty
       \lesssim\int_0^{1/\epsilon} e^{-t\psi(\xi^2)/2}\,d\xi .
$$
事实上尾部用 $\widehat\phi$ 的可积性付 $C\epsilon^{-1}e^{-t\psi(\epsilon^{-2})/2}$，由 $\psi$ 的单调性吸收。两式相乘并对 $0<t\le T_0$ 积分，得到
$$
              C\sqrt a\int_0^{1/\epsilon}
                  \min(1,\psi(\xi^2)^{-1/2})\,d\xi
                   \le C'\sqrt a\,A(\epsilon).
$$
以后用到 $T_0$ 的存活率和 $\sup_z G w_\epsilon(z)\lesssim1$，后一项由面内奇性 $\rho<2$ 一致成立。势核换算中的 $\alpha$ 固定，得 (2)。

对[整球的分格递推 (3)](../overlap/whole.md#不要求活动点在球心)，把其中的 $w$ 取 $w_\epsilon$。每个固定 $r,\epsilon$ 仍用原有光滑窗，故先送格距时换端式有效。递推常数里，第一项改为 $C A(\epsilon)r\sqrt{\Phi(d)}$，其余项原样，因为第二次用钟时把选点筛选保留在同一个起窗下。大半径的初值用 $\sup G w_\epsilon\lesssim1$。因 $A(\epsilon)\ge1$，除以 $A(\epsilon)$ 后即可按原归纳得到整球上界 $C A(\epsilon)r\sqrt{\Phi(r)}$。再用[一张格面的终窗](../frame/face.md#一张格面的终窗)，指数项按 (2)，线性项按刚才的整球上界，给出 (1) 第一行的上界。

## 靠近面以后保留一对相邻端点

把终点 $v$ 限在 $f$ 有固定正底的开方片中，另要求 $v$ 在其所属 $D$ 的中央半宽方片。对充分小 $r$，可保留固定正面积，并保证 $f$ 在 $v$ 周围半径 $r/8$ 内仍有固定正底。把起点的横坐标 $u$ 限制在 $|u-v|<\delta r$，$\delta<1/16$ 待选。若首达点不在 $D$，则路径须经过 $D$ 侧壁中至少一张所在的坐标面。每一面可用[真实配对路的反射界 (6)](../../continuity/real-wick.md#反射图和二阶球谐)付出镜像普通二点，包含远处的周期对面。起点、终点到该侧壁都有固定比例的间隙，故在磁单位下各项的极限上界为 $G(r/4)$，必要时把常数 $1/4$ 缩小。

记起点深度为 $t\in(\epsilon,2\epsilon)$。固定 $r,\epsilon$ 的每份普通核都在分离处取限。直接在原二点减去上述损失，积去 $u$，在固定正倍数下至少保留
$$
  \int_{|s|<\delta r}G((t,s))\,d^2s-C(\delta r)^2G(r/4)
           \ge Z(\delta r)-Z(2\epsilon)-C(\delta r)^2G(r/4).
$$
第一项的计算用径向性，半径从 $t$ 积到 $\sqrt{t^2+\delta^2 r^2}$。若括号为负仍可用非负性。由正 Yukawa 混合，$sG(s)$ 不增，故 $(\delta r)^2G(r/4)\lesssim\delta Z(\delta r)$。固定小 $\delta$，再对深度和终点积分，得 (1) 的下界。

## 总向量和分项的区别

由反射，$W^\epsilon$ 与 $P$ 的平方距离等于两个起窗之差在跨面磁核下的二次型。零层两点可按 $\rho<2$ 去对角。对 $v$ 固定，在另一横坐标上用有界密度及径向不增性，
$$
 \int_{\mathbb R^2}\big[G((0,s))-G((t,s))\big]\,d^2s\le Z(t).
$$
先在圆盘内积分，外边缘给非正项，再放开圆盘即可。以 $W^\epsilon$ 的自反射项不超过 $P$ 的自反射项，直接估计交叉项与后者的差，得到 (1) 第二行。

若谱总质量无限，$r/\sqrt{\Phi(r)}\to0$。可先使 $\epsilon\downarrow0$，再选更小的 $r\downarrow0$，使 $r A(\epsilon)/\sqrt{\Phi(r)}\to0$。沿这批尺度，$\|W^\epsilon-P\|$ 趋零，但
$$
    \liminf_R\frac{\sum_D\|W^\epsilon_D-P_D\|^2}
                         {\sum_D\|P_D\|^2}
          \ \ge\ 1-O\big(r A(\epsilon)/\sqrt{\Phi(r)}\big).
$$
反向若先定 $r$，再令 $\epsilon$ 足够小，(1) 保证同胞内积至少有固定比例。因而只凭总向量的二阶连续性，尚不能把远窗首达的同胞比值从面上起点直接传回去。
