# 随机整函数的同方向导数

本页证明[有符号导数](velocity.md)在全部阶数上的版本。相比直接微分[随机源极限](random.md)，这里的方向也依赖于随机源，且一般不在原先非负磁窗的有界集合内。最后得到一个确定的二次修正。

## 结论

沿用上述两页的 $f,W,\xi,G,R_f,S,u,L,B,D,r$，记 $Z(a,b)=e^{K(a,b)}$ 为经零场归一的配分函数。假设 $B=O(1)$ 且 $D\to0$。定义 $P(t)=Z(t f,\xi)$，
$$
P_*(t)=\exp(t u^\mathsf T\xi-\tfrac12t^2\xi^\mathsf T R_f\xi).
$$
则在每个固定复圆盘上，
$$
\boxed{\quad
\left.\partial_s\log Z(t f+s\xi,\xi)\right|_{s=0}
=\xi^\mathsf T G\xi
-t\xi^\mathsf T(S+GWG)f
+t^2u^\mathsf T WSf+o_{\mathbb P}(1).
\quad}\tag{1}
$$
余项按圆盘上的上确界理解，该盘内无零点的概率趋于一。也有无分母版本，$\tau=\sum w_i$，右边前三项之和记为 $F(t)$，则
$$
\left.\partial_s Z(t f+s\xi,\xi)\right|_{s=0}-\tau P(t)
=P_*(t)(F(t)-\tau)+o_{L^2}(1).
\tag{2}
$$
从两边都扣除迹是必要的，$\tau$ 未必有界。式 (1) 中的 $\xi^\mathsf T G\xi-\tau$ 在 $L^2$ 中一致有界，线性系数也如此。若 $Wu=f$，二次项的系数为 $r\ge L/2$。

## 梯度向量

首先有
$$
\begin{aligned}
\mathbb E_\xi\|W^{1/2}(R_\xi f-Sf)\|^2
&=2\sum_{ijk}w_iw_jw_k J(if;jk)^2\\
&\le2\operatorname{tr}(WR_f WGWG)\le C\sqrt D B^{3/2}.
\end{aligned}\tag{3}
$$
首式是二次高斯式的方差。由固定 $j,k$ 的半正定性，$J(if;jk)^2\le J(ff;jk) J(ii;jk)$，最后一个因子至多 $G_{ij}G_{ik}$。求和，再用平方迹估计即得。特别地，$Z_i=(R_\xi f)_i$ 虽由所有噪声决定，整个向量在加权平方范数下趋近确定量。

写 $v(t)=\nabla_a Z(t f,\xi)$，其中梯度在代入 $t f$ 之前取。对任意固定 $T$，有
$$
\mathbb E_\xi\sup_{|t|\le T}
\left\|W^{1/2}\{v(t)-P_*(t)(G\xi-t R_\xi f)\}\right\|^2
\longrightarrow0.
\tag{4}
$$
证明在[逐点移动的实对称表示](velocity.md#方向导数在概率下也不能趋零)中，令 $h_{ij}$ 表示将移动方向取 $e_i$ 后 $H$ 在 $A$ 本征基中的第 $j$ 个对角元，故 $h_{ij}\ge0$。不同 $i$ 不要求共用同一表示。$A$ 的本征值 $\lambda_j$ 给出 $P(t)=\prod_j(1+t\lambda_j)$。于是
$$
v_i(t)=P(t)(G\xi)_i
-t\sum_j\lambda_j^2 h_{ij}\frac{P(t)}{1+t\lambda_j},\qquad
\sum_j\lambda_j^2 h_{ij}=Z_i .
$$
这里先在有限匹配逼近中写，$G$ 和 $Z_i$ 均按当时的系数定义。置 $m=\xi^\mathsf T R_f\xi$，$e=p_4(f,\xi)$。在 $T e^{1/4}<1/2$ 时，
$$
|v_i(t)-P(t)((G\xi)_i-t Z_i)|
\le 2T^2 |P(t)| e^{1/4}Z_i .
$$
无条件时，以[实根乘积估计](random.md#随机整函数)对去掉一个因子的乘积使用同一估计，得到
$$
|v_i(t)|\le (|(G\xi)_i|+T Z_i)
\exp\big(T|u^\mathsf T\xi|+T\sqrt m+T^2m/2\big).
$$
两个不等式在去掉匹配截断后都成立。$G\xi$ 的加权平方范数期望为 $B$，各固定高阶矩一致有界。$Z_i$ 是非负二次型，按高斯矩界及 $0\le Sf\le GWu$，$Z$ 向量的加权范数也有同样性质。指数项的固定阶矩最终一致有界，见随机源的证明。因 $e\to0$ 依概率成立，且 $P-P_*$ 在该盘上所有固定有限阶矩趋零，于是得 (4)。

## 散度与迹的抵消

令 $\eta$ 为标准高斯使 $\xi=W^{1/2}\eta$，记 $\delta h=\eta^\mathsf T h-\sum_i\partial_{\eta_i} h_i$。若向量多项式 $h$ 次数至多 $k$，则
$$
\|\delta h\|_{L^2}\le\sqrt{k+1}\,\|h\|_{L^2}.
$$
见[三次多项式情形](velocity.md#方向导数在概率下也不能趋零)的分部积分证明，一般次数只把梯度估计中的三换成 $k$。式 (4) 花括号内 $t^j$ 的系数是 $\xi$ 的 $j+1$ 次多项式，来自两侧电荷平衡。对半径 $2T$ 使用 (4)，以 Cauchy 公式估计每个系数，乘 $\sqrt{j+2}$ 后在半径 $T$ 上求和仍趋零。因此 (4) 中整个差的高斯散度也在该盘上以 $L^2$ 趋零。这一步要求保留 $P_*$ 的随机二次系数，保持系数次数的可见性。

对 $P_*(t)(R_\xi f-Sf)$ 同样使用 (3)，多项式的高斯矩比较将 (3) 的收敛提升到任意固定有限阶矩。该项乘 $W^{1/2}$ 后的散度也趋零。故
$$
\delta(W^{1/2}v(t))
=\delta(W^{1/2}P_*(t)(G\xi-tSf))+o_{L^2}(1).
$$
各级数本身及逐项散度在稍大盘上收敛，可先对有限次截断分部积分，再由高斯散度的闭性取极限，也可按 $t$ 的 Taylor 系数直接比较。

左边恰是 (2) 的左边，因为 $\partial_{a_i}\partial_{b_i} Z=Z$。这里已经回到单位圆模型，不对有限克隆截断假定该恒等式。右边的主项为
$$
P_*\left[\xi^\mathsf T G\xi-t\xi^\mathsf T Sf-\tau
-(t u-t^2 R_f\xi)^\mathsf T W(G\xi-t Sf)\right].
$$
所有含 $W^{1/2}R_f\xi$ 的项趋零，因为其平方范数期望为 $O(DB)$。其余各项正好给 (2)。最后 $P/P_*\to1$ 依概率在固定盘上一致成立，$\sup_{|t|\le T}|1/P_*|$ 在概率下有界，且 $F(t)-\tau$ 的上确界在概率下有界，故得到 (1)。

## 含义

(1) 的 $t^2$ 项给出[方向导数的量级](velocity.md#方向导数在概率下也不能趋零)，各更高固定次的系数在该假设下必须消失。这里控制的是把**同一**个随机负源加入正源时的一阶导数。若把随机方向简单换成独立噪声，迹项及二次修正都会改变。此证明没有给出沿该方向移动正距离时的统一逼近。
