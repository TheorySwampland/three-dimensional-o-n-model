# 四根以上隐藏轴允许拆成任意同长度轮廓

**研究推导，待复核。** 用[平面转动 (1)](latitude.md#记号与结论)及[合并操作](../plateau/gather.md#结论)的设定。取三维最近邻铁磁单位球面、固定有限 $N\ge3$、偶周期磁化率端点 $\beta_*$、W 和可积二荷纪录的纯牛顿平台。隐藏一个真子块 $I$，$2\le k=|I|<N$。$\dot H^1$ 采用三维梯度范数与 $L^6$ 代表元。

## 结论

取 $F,H\in\dot H^1(\mathbb R^3;\mathbb R^k)$，$|F|=|H|=P$，$P$ 不要求处处正或光滑。则
$$
       \boxed{\qquad
         \mathsf D(Q\mid Q_F)=o(t^2)
                   \quad\Longrightarrow\quad
                      \mathsf D(Q\mid Q_H)=o(t^2)
         \qquad}                                                   \tag{1}
$$
在以下任一情形成立。

* $k\ge4$。
* $k\ge2$，$H$ 在一个闭半球内，即某一固定单位向量 $e$ 满足 $e\cdot H\ge0$。

第一种尤其适用于 $N\ge5$ 且只给出一根真实轴。第二种去掉了[先前半球结论 (2)](latitude.md#记号与结论)对 $P$ 的限制。由[给定资料后的变分](../plateau/gather.md#只换条件律)，$k\ge4$ 时对任意固定 $U\in\dot H^1$ 都有
$$
 \boxed{\quad
    A_I(U)\ \longrightarrow\
       \sup_{|H|=P}
       \left((U,H)-\tfrac12\|H\|^2+\tfrac12\|P\|^2\right)
             \qquad\text{在 }Q\text{ 下依概率}.
    \quad}                                                         \tag{2}
$$
确实每一项下界先用 (1) 再用该页 (9) 的凸下界，上界是合并页的 (3)。任意固定正概率的事件上仍可这样比较。半球情形在 $U=Gz$ 且 $z$ 也处在闭半球内时有同一结论，可将所试轮廓的垂直于赤道的分量折成非负。以上的方向允许事先通过常数旋转指定，因 $K_I$ 对整体正交旋转不变。

## 可用平面转动得到的方向

按合并页，先达到 $P e_1$。用[能量闭合](latitude.md#任意多个坐标)，只需在梯度范数下逼近目标。首先对任意光滑的单位向量场 $m$，若在某个大球外恒等于一固定向量 $c$，则 $P m$ 可以这样逼近。

先处理有一份光滑变形 $m_s$，$0\le s\le1$，由常向量到 $m$，变形始终在同一紧集之外为原来的常向量。可以把变形分为有限个小步，每步新旧方向一致接近。对相邻两份 $u,v$，有光滑的正交矩阵
$$
            A=I+B+B^2/(1+u\cdot v),\qquad
                            B=v u^{\mathsf T}-u v^{\mathsf T},
$$
把 $u$ 变到 $v$。只要步长充分小，$A$ 在单位阵的固定邻域。依次使用每一坐标面的转角构成的矩阵乘积，在角度全零处的微分是反对称矩阵空间的一组基。因此可用局部逆把 $A$ 精确写为有限个光滑紧支角的平面转动。依次应用[平面转动](latitude.md#记号与结论)，即可达到 $P m$。起始常向量的改变用常数旋转。

现在只知 $m$ 在半径 $R_0$ 以外恒定。对 $L>2R_0$，构造带光滑截断的径向压缩 $T_L$。在 $|x|\le L$ 取 $T_L(x)=x$。在 $L<|x|<2L$，将半径从 $|x|$ 平滑改为 $2R_0$，用凸组合且留固定比例的过渡带，始终不进入 $R_0$。在 $2L<|x|<3L$ 再把 $2R_0$ 光滑降到零，最后外侧恒取零。方向不变。这样 $m(T_L)$ 由 $m(sT_L)$ 从常向量 $m(0)$ 变来。$m(T_L)$ 与 $m$ 在 $|x|\le2L$ 相同，在其余区域上的梯度至多为 $C_m/L$，且只在末层有变化。因此
$$
       \|P\,m(T_L)-P m\|^2
            \lesssim_m\int_{|x|\ge2L}|\nabla P|^2+
                    L^{-2}\int_{2L<|x|<3L}P^2\longrightarrow0 .
$$
这一步避免了对紧化以后球面映射的同伦类作额外限制。

## 带自身长度的光滑逼近

令 $n=H/P$ 在 $P=0$ 处任取固定单位向量。如果 $P$ 恒为零，结论直接。取严格正的径向光滑概率密度 $\eta(x)=c\exp(-\sqrt{1+|x|^2})$，写 $\eta_\epsilon(x)=\epsilon^{-3}\eta(x/\epsilon)$，下标 $\epsilon$ 表与它卷积。定义
$$
          b_\epsilon=H_\epsilon/P_\epsilon,\qquad
                |b_\epsilon|\le1,\quad|\nabla b_\epsilon|\le C/\epsilon .
$$
后一步用 $|\nabla\eta|\le\eta$ 和分母正。对 $P$ 有
$$
                    \|P-P_\epsilon\|_2=o(\epsilon).
$$
确实 Fourier 乘子 $(1-\widehat\eta(\epsilon\xi))/(\epsilon|\xi|)$ 一致有界且对每个非零 $\xi$ 趋零，使用梯度二范数即可。因此
$$
       P\nabla b_\epsilon
        =(P-P_\epsilon)\nabla b_\epsilon+
                    \nabla H_\epsilon-b_\epsilon\otimes\nabla P_\epsilon
               \longrightarrow D=\nabla H-n\otimes\nabla P
                                       \quad\text{于 }L^2 .
                                                                    \tag{3}
$$
这里 $b_\epsilon\to n$ 在 $P>0$ 处几乎处处成立。在 $P=0$ 处 $\nabla P,\nabla H$ 几乎处处为零，且 $D$ 在各空间方向上与 $n$ 垂直。对 $P>0$ 处这是对 $|H|$ 作链式微分的结果。

再将每个 $b_\epsilon$ 在足够远处平滑截到常数 $e_1$，取和常数的凸组合，保持模长不超过一，半球情形先取 $e=e_1$ 从而仍有第一坐标不小于零。由 (3) 及 $P\in L^6$，额外误差可趋零。于是得到光滑向量 $b_j$，每个在足够远处恒定，满足 (3) 及上述几乎处处收敛。

## 规范到单位球面

对 $a\in\mathbb R^k$ 写 $L_a(b)=(b-a)/|b-a|$。只要 $|a|<1/2$，在单位向量 $u$ 处有
$$
       |L_a(u)-u|\le C|a|,\qquad
          |(d L_a(u))v-v|\le C|a|\,|v|\quad(v\perp u).
$$
半球情形取 $a=-\delta e_1$，$0<\delta<1/2$。因 $|b_j-a|\ge\delta$，$L_a(b_j)$ 光滑。按 (3) 和支配收敛，
$$
      \nabla\big[P L_a(b_j)\big]\ \longrightarrow\
         L_a(n)\otimes\nabla P+(dL_a(n))D
                             \qquad\text{于 }L^2 .
                                                                    \tag{4}
$$
送 $\delta\downarrow0$ 即得到 $\nabla H$。

若 $k\ge4$，取 $a$ 在半径 $\delta$ 的球内均匀。每个 $b_j$ 的像在 $\mathbb R^k$ 中为零测集，因为定义域三维，紧集上 Lipschitz，故几乎必然 $L_a(b_j)$ 都光滑。而且
$$
                 \sup_b\mathbb E_a|b-a|^{-2}\le C_k\delta^{-2}
$$
由直接积分成立。于是 (4) 在 $a$ 的平均平方误差下仍然成立。具体地，对 $P\nabla b_j-D$ 用此上界与 (3)，另对 $(d L_a(b_j)-d L_a(n))D$ 先在每个满足 $P>0$ 和 $b_j\to n$ 的位置使用 $|b_j|\to1$，使分母最终一致远离零。再按同一矩界以 $C_k\delta^{-2}|D|^2$ 支配其平均平方。含 $\nabla P$ 的项只用单位长度。故先取 $\delta$ 小，再取 $j$ 大，可以选到光滑且在远处恒定的方向 $L_a(b_j)$，乘 $P$ 后按能量任意逼近 $H$。由首节的转角构造完成 (1)。

在 $k=3$ 时，上面的逆平方平均仍有限，但不能用定义域维数保证 $a$ 避开 $b_j$ 的像。对该情形这里只主张半球结论。

## 单轴反号的剩余条件

若要把 (1) 做到任意 $k\ge2$，有一个只需一维条件符号的充分条件。给出一根实轴以外的一切真实轴，使用合并页同一类共同极限。若任意实标量 $f\in\dot H^1$ 都有
$$
      \mathsf D(Q\mid Q_{|f|})=o(t^2)
                \quad\Longrightarrow\quad
      \mathsf D(Q\mid Q_f)=o(t^2),                                   \tag{5}
$$
允许底律先作外轴高斯平移，就足够。事实上在 $k$ 轴上先取 (1) 的半球版本，达到 $(|H_1|,H_2,\ldots,H_k)$。把 $Q$ 按这份平移的条件核补成全律，投到除第一轴以外都给出的资料上，正符合 (5) 的前提。用 (5) 后再投回 $I$ 的资料，即得 $H$。这里需允许任意具有所给熵上界的 $Q$，只在 $Q=Q_{|f|}$ 上给一个同阶熵界不自动允许这次换律。

可以把 (5) 的缺项写成条件 Ising 的压力差。令 $V_l$ 为[纯虚转角前的罚项](latitude.md#用一个二次罚项表示能量)，$A_{\{1\}}$ 在给出的资料上只隐藏第一轴。在 (5) 的前提下，结论等价于
$$
      \limsup_l\limsup_{t\to\infty}
      \mathbb E_Q\big[A_{\{1\}}(G(V_l|f|))-A_{\{1\}}(G(V_l f))\big]
                         \le0 .
$$
确实[同页 (4)–(5)](latitude.md#用一个二次罚项表示能量)在这里只用熵、能量及凸性，适用于实标量，且 $\|f\|=\||f|\|$。方括号逐份非负，由有限图的铁磁 Ising 正展开及极限即得。真实反号对应处处平行或反平行的外场。仅有光滑平面转角的二阶估计不能用在一根实轴上，本页未证这项消失。
