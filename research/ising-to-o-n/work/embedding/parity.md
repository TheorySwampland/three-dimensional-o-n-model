# 自由端角的闭迹奇偶与开迹修正

在[折叠公式](fold.md)的有限图上，令 $D\subset A$ 保持零角，$E=A\setminus D$ 待逐点自由积分。先令 $B$ 是场标签，即只在 $P$ 图给若干物理点加任意非负纵场，$F$ 图不加这些场。若要把普通顶点 $B$ 固定，则在文末送场强到无穷即可。令
$$
 \Delta=\log\frac{Z_{A,P}Z_{D,F}}{Z_{A,F}Z_{D,P}},\qquad
 m_i=\langle\cos\theta_i\rangle_{D,F}\quad(i\in E).
$$
以下给出三个读数的共同概率表示。$t_i$ 总在 $A$ 全固定、$B$ 加场时计算，$T=\sum_{i\in A}t_i$。

## 端点处继续配对

将 $Z_{D,F}Z_{A,P}$ 作[双角展开](../ising-i/return.md#两个平行场强)，令 $F,P$ 的角分别为 $\alpha+\delta,\alpha-\delta$。每条物理边展开为两层都具有相同重数的边，$B$ 处的场成为两层之间的竖边。在普通内点分别按层作圆周 Wick 配对。$D$ 的两层端点均给向量 $X=(1,0)^{\mathsf T}$，不配对。

在 $i\in E$，若原 $F$ 角为 $\theta_i$，则上下层共同向量为 $u_i=(\cos(\theta_i/2),\sin(\theta_i/2))^{\mathsf T}$。上下各有 $l_i$ 个半边，故总次数偶，$\theta_i/2$ 的半圆积分与整圆积分相同。于是把这 $2l_i$ 个半边**合在一起**作圆周配对，每种配对权 $1/(2^{l_i}l_i!)$。最终只有闭迹和以 $D$ 为两端的开迹。每条闭迹的颜色迹为二，开迹为一。归一化得到下文的期望 $\mathbb E$。

给每条迹任取一个行进方向，上下层号分别为 $+1,-1$。令
$$
 k_\ell=-\sum_{s\in\ell\text{ 的竖边}}\epsilon_{s,\mathrm{in}},
 \qquad
 h_\ell(i)=\sum_{r\in\ell\text{ 在 }i\text{ 的配对}}
 \frac{\epsilon_{r,\mathrm{in}}-\epsilon_{r,\mathrm{out}}}{2}
 \quad(i\in E).
$$
对开迹，给起点和终点所在的 $D$ 顶点分别计入 $-\epsilon_{\rm start}/2$ 与 $+\epsilon_{\rm end}/2$ 作为 $h_\ell(i)$，起终点相同时相加。由于只有 $E$ 的配对和竖边可能改变层号，$\sum_{i\in A}h_\ell(i)=k_\ell$。反向时所有这些量同时变号。

## 三个等式

有
$$
 \boxed{\quad
 e^{-\Delta}=\Pr\{\text{每一条闭迹的 }k_\ell\text{ 都是偶数}\}.
 \quad}                                                       \tag{1}
$$
并且
$$
 \boxed{\quad
 t_i=\mathbb E\sum_\ell h_\ell(i)k_\ell,\qquad
 T=\mathbb E\sum_\ell k_\ell^2 .
 \quad}                                                       \tag{2}
$$
设 $N_i$ 是 $i$ 处属于闭迹的配对数，按访问次数计。则
$$
 \boxed{\qquad
 1-m_i=\mathbb E\frac{1+N_i}{1+l_i}.
 \qquad}                                                       \tag{3}
$$

为证 (1)，交换 $E$ 上哪一份物理角自由，另一份仍固定零。此时只须把这些点的下层向量从 $u_i$ 改为 $\operatorname{diag}(1,-1)u_i$。故每次在 $E$ 换层的配对都插入一次反射。开迹两端都是 $X$，权不变。闭迹上反射的次数与竖边数同奇偶，一旦是奇数，颜色迹变成零。其余闭迹的迹仍为二。归一化后即为 (1)。

对 (2)，将 $P$ 的各端角改成 $\psi_i$，保持 $F$ 不动。以 $R(a)$ 表示平面转动，$E$ 上两层向量改为 $R(\epsilon\psi_i/2)u_i$。配对时一入一出的旋转因子给 $R((\epsilon_{\rm in}-\epsilon_{\rm out})\psi_i/2)$，开端点给相应的半角。故
$$
 \frac{Z_{A,P}(\psi)}{Z_{A,P}(0)}
 =\mathbb E\prod_\ell\cos\left(\sum_i h_\ell(i)\psi_i\right).
$$
沿单点和全一向量各求一次导数得 (2)。最后，在 $i$ 插入 $1-\cos\theta_i=2(u_i\cdot Y)^2$，其中 $Y=(0,1)^{\mathsf T}$。多出的两个 $Y$ 腿配在一起给 $1/(l_i+1)$。若分别配到旧的半边上，把这两条旧半边接回即可得到一条标记配对，两种顺序给因子二。它所在的开迹原来两端为 $X$，插入 $YY^{\mathsf T}$ 后为零。闭迹的迹则从二变为一。合并即得 (3)。

## 乘积读数

闭迹上 $\sum_{i\in E}h_\ell(i)k_\ell=k_\ell^2$。要把 (1) 的奇数次事件按 $t_i(1-m_i)$ 分配，一种尝试是直接在 (2) 求导时加入 (3) 的局部插入。以下给出准确的余项。

对于一条开迹，令 $r$ 遍历它在 $i$ 的各次配对，$s$ 遍历它的竖边，排序取自上述行进方向。写
$$
 O_\ell(i)=
 \sum_{s<r}\epsilon_{s,\mathrm{in}}\epsilon_{r,\mathrm{out}}
 -\sum_{r<s}\epsilon_{s,\mathrm{in}}\epsilon_{r,\mathrm{in}}.
$$
则
$$
 \boxed{\quad
 t_i(1-m_i)=\mathbb E\left[
 \sum_{\ell\text{ 闭}}h_\ell(i)k_\ell+
 \sum_{\ell\text{ 开}} O_\ell(i)\right],\quad i\in E .
 \quad}                                                       \tag{4}
$$
确实，全 $A$ 的角微分可换成 $P$ 右场沿反向的角微分。令 $J=R'(0)$，则标记一条竖边给 $-\epsilon_{s,\mathrm{in}}J$，与 $i$ 的角微分共同作负混合导数。在 $i$ 的半边 $a$，角微分插入 $\epsilon_a Ju_i/2$。利用
$$
 2(u_i\cdot Y)^2Ju_i
 =2(u_i\cdot Y)(u_i\cdot X)u_i-2(u_i\cdot Y)X ,
$$
第一项在对所有半边求和时由 $\sum_a\epsilon_a=0$ 消去。剩余项在配对 $r=(a,b)$ 的有序入、出方向给矩阵
$$
 M_r=-\epsilon_a XY^{\mathsf T}-\epsilon_b YX^{\mathsf T}.
$$
两项对应标记了配对的哪一个半边。若入、出异层，矩阵为 $\epsilon_a J$，与不插入 $1-\cos\theta_i$ 时相同。若入、出同层，矩阵对称且迹为零，乘上竖边标记后迹仍为零。因此闭迹部分与 (2) 相同。两标记在不同迹上时各自只有一个非对角矩阵，读数为零。两者在同一开迹时，用 $X$ 对按顺序相乘的矩阵取两端收缩，计入负混合导数的符号，正好得到 $O_\ell(i)$。这证明 (4)。

对 (4) 求和可写成
$$
 \mathbb E\sum_{\ell\text{ 闭}} k_\ell^2
 =\sum_{i\in E}t_i(1-m_i)
   -\mathbb E\sum_{\ell\text{ 开}}\sum_{i\in E}O_\ell(i).
$$
开迹修正在单条迹上可有两种符号。例如从上层进入一个上层同层配对，随后走一条竖边到下层，没有其它换层和自由端配对时，其贡献为负一。这里没有证明期望下能忽略该项。即便控制了左边，按奇偶事件的并界首先控制的是 $1-e^{-\Delta}$，还需要处理大压强下的对数。

所有图展开及固定阶的角微分在有限场时由指数级数绝对收敛保证。把 $B$ 当成普通固定顶点时，(1) 至 (4) 的整项右边可取纵场趋于无穷的极限，等号左边按相应的有限图直接计算。无需声称无限多竖边本身有配对概率极限。
