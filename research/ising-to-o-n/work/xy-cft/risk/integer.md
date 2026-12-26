# 一组整数流的二次矩增量控制全部联合概率

**有限图推导，待复核。** 取[两份增边图](phasegap.md)的设置。对各边给任意 $b_e\in\mathbb Z^m$，$I_e$ 为无相位时相应的有向净整数流。令
$$
         Y=\sum_e b_e I_e,\qquad
         p(k)=\Pr_J(Y=k),\qquad p'(k)=\Pr_{J'}(Y=k)
                           \quad(k\in\mathbb Z^m).
$$
这里撇号表示加强后的图，$0\le J\le J'$。置
$$
       S=\sum_k |k|^2p'(k),\qquad L=\sum_k |k|^2(p'(k)-p(k)).
$$
则 $0\le L\le S$，对绝对常数 $C$，
$$
   \boxed{\qquad
     \sum_{k\in\mathbb Z^m}(1+|k|^2)\,|p'(k)-p(k)|
                         \le C e^{C S} L .
        \qquad}                                                      \tag{1}
$$
常数不另依赖 $m$、图大小、权重范围或边数。特别是在 $S$ 一致有界时，(1) 左侧与二次矩增量同阶。可保留某个指定标记事件下的净荷一二次矩，事件可逐图任意选取。若还除以该事件的概率，则需另计分母。

## 所有方向只付一次迹

写 $F(\theta),F'(\theta)$ 为 $p,p'$ 的特征函数，$\theta\in\mathbb R^m$。它们正是所有边的相位取 $a_e=b_e\cdot\theta$ 时的归一配分。令 $G=F-F'\ge0$，取第 $j$ 坐标上二阶矩及其增量为 $S_j,L_j$，则 $S=\sum S_j,\ L=\sum L_j$。由[积分后的微分不等式 (3)](phasegap.md#积分后的微分不等式)，在其余坐标**任意固定**时，
$$
      |\partial_jG|^2\le G(\partial_j^2 G+S_j G+L_j).
$$
因此对任意共同的 $u>0$，
$$
                    \partial_j^2\log(G+u)\ge-S_j-L_j/u .
$$
每个变量的周期均为 $2\pi$，从它的最大点向任一点积分两次，得本坐标的振幅至多 $\frac{\pi^2}{2}(S_j+L_j/u)$。按坐标作望远镜并用 $G(0)=0$，有
$$
                 G(\theta)+u\le u
                   \exp\!\left(\tfrac{\pi^2}{2}(S+L/u)\right).
$$
取 $u=L$，$L=0$ 时送 $u$ 趋零。对全部角作 Haar 平均得到
$$
                  0\le p(0)-p'(0)\le e^{C(1+S)} L .                \tag{2}
$$
若 $S$ 小也不需单独支付常数级误差。

## 从原点回到整份表

把 $\theta$ 当作另外 $m$ 个自由角，积分后读 $\cos(k\cdot\theta)$，其均值恰为 $p(k)/p(0)$。增大任一边强，该均值不减。具体地，增量的导数是两个整数余弦的协方差。用两份自旋角同时作半和、半差的双角展开，两个余弦差各变为两枚正弦的乘积乘负二，其余作用之和为非负系数的同一对余弦乘积，积分逐项为平方。故
$$
                   \frac{p'(k)}{p'(0)}\ge\frac{p(k)}{p(0)}
                       \qquad(k\in\mathbb Z^m).                     \tag{3}
$$
而[实相位二次界](../../walsh/finite/opposite.md)与 Jensen 给
$$
           p(0)\ge p'(0)\ge
              \int e^{-\theta^{\mathsf T}E_{J'}[Y Y^{\mathsf T}]\theta/2}
                            \,\frac{d\theta}{(2\pi)^m}
                   \ge e^{-\pi^2S/6},
$$
积分域为 $[-\pi,\pi]^m$。由 (3)，$p'$ 保留了 $\lambda p$，其中 $\lambda=p'(0)/p(0)$。因此
$$
 \begin{aligned}
    \sum_k(1+|k|^2)|p'(k)-p(k)|
         &= L+2\sum_k(1+|k|^2)(p(k)-p'(k))_+\\
         &\le L+2(1-\lambda)(1+S).
 \end{aligned}
$$
代入 (2) 即得 (1)。还可相应耦合两批净量，使得不同的样本权重乘 $1+|Y|^2+|Y'|^2$ 的期望至多 $C e^{CS}L$，只需把逐点最小的质量在相同取值处配对。

## 带背景时各端的净荷

在 XY 内图加 $m$ 组非负场 $u_j$ 及非负背景 $w$，后来再增加 $v\ge0$，全部方向为第一轴。将各 $u_j$ 视作不同的固定标签，$Y_j$ 读在该标签上的总净量。令 $h=\sum_j u_j+w$。按[标签角曲率](../../lee/phase/rayleigh.md#标签相位与重定向)及[横向核单调](../../lee/response.md)，
$$
  \begin{aligned}
   S&=\sum_j u_j^{\mathsf T} K_{h+v}(h+v-u_j),\\
   L&=\sum_j u_j^{\mathsf T}
        \left[K_{h+v}v+(K_{h+v}-K_h)(h-u_j)\right]\\
    &\le \left(\sum_j u_j\right)^{\mathsf T}K_{h+v}v .
  \end{aligned}
$$
因此对全部已有标签的联合净荷，只要指定的总横向贯穿趋于零且 $S$ 有界，增场前后按 (1) 收敛。对互不交的硬钉扎可直接把它们当作角变量固定的标签，将各组到内点的边作为场腿。标签之间的直连边可保留为不含内点的项，新增直接通向固定正方向的键只把其强度加在上述 $L$ 上界。

若 $A$ 是一组端点，$B$ 是待钉的另一端，背景 $W$ 已固定，取 $m=1$。在[随机的分隔片](../screen/ground.md#只对横向曲率逐路截断)下假定 $T(A,B\cup W)\le S_0$。则 $A$ 的完整整数净量在增钉 $B$ 前后的上述带权变差，按背景掩膜平均，至多为
$$
                  C e^{CS_0} T(A,B)
                            \prod_j(1-p_j).
$$
这是对已经整端钉扎时的**净整数流**所作比较，不把一枚净量当成整张真角表。
