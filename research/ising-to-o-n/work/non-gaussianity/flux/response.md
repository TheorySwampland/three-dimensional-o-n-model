# 只在隐藏振幅上支付预解式误差

**研究推导，待复核。** 取[常向量预解式](resolve.md)的 $q,v,b,u,\alpha,A=L^2$，$D=160$。仍用未分组的真密度 $p$。这一页把辅助常向量方程改在[给定逐色绝对值](green.md#一个实向量场的比较)后的律上求解，这样所得辅助场逐分量非负。必须保留切换微分算子的误差。

令 $p_R$ 为给定外界和全部逐色振幅 $R$ 后的报告律。写
$$
         m_R=\mathbb E[X\mid Y,\sigma,R],\qquad
         C_R=\operatorname{Cov}(X\mid Y,\sigma,R).
$$
把 $R$ 忘掉时相应量为 $m,C$。用尖括号表示固定报告和真实外界后对 $R$ 的条件平均，因而
$$
          S_R=m_R-m,\qquad P=\langle S_R S_R^{\mathsf T}\rangle,
                  \qquad C=\langle C_R\rangle+P .
$$
分组只在报告上改权，尖括号不随组号改变。定义
$$
        h_R=(Q_{p_R}+\alpha)^{-1}\mathbf1,\qquad
        H=\langle h_R\rangle,\qquad
        \Gamma_{ij}=\langle h_{R,i} S_{R,j}\rangle .
$$
真实 Ising 正关联给 $C_R$ 逐元非负，所以 $h_R\ge0$。确实向量二次型的对角部分在取逐坐标绝对值后不增，非对角部分也不增，而与 $\mathbf1$ 的配对不减。预解式的严格凸极小化给结论。

## 结论

令 $\varepsilon_i=\operatorname{sgn} b_i$，
$$
     \Delta_R=\sum_i\mathbb E_{p_R}Y_i+\alpha f_R,\qquad
     f_R=(H_{p_R}+\alpha)^{-1}
                       \sum_i (Y_i-\mathbb E_{p_R}Y_i).
$$
$H_{p_R}$ 是[标量微分算子](resolve.md)。在
$$
 \boxed{\begin{aligned}
     Z_L=\mathbb E_*\bigg[
         &\sum_{i,j} H_i P_{ij}(\varepsilon_i b_j-u_j)
                 +\sum_i\langle\Delta_R S_{R,i}\rangle u_i\\
         &-\sum_{i,j}(\Gamma_{ij}-\Gamma_{ji})\partial_j u_i
                    \bigg]
 \end{aligned}}                                                     \tag{1}
$$
中每项只收费振幅引起的**条件协方差**。有
$$
       A^{-1}\mathbb E_* |v|^2
       \lesssim \sqrt{\log(2L)}
          \left[\sqrt{\frac{\log(2L)}{\alpha L}}
                   +\sqrt{\alpha\chi_L}
                   +\frac{(Z_L)_+}{A}\right]+L^{-10}.                \tag{2}
$$
可在 (1) 再加
$\mathbb E_*\sum_{ij}H_i\langle C_{R,ij}\rangle(\varepsilon_i b_j-u_j)$，这是非正项。末行只读 $\Gamma$ 的反对称部分，而 $\partial_j u_i=\varepsilon_i\partial_j b_i$。$b$ 本身是梯度，故只在异号方向留下混合导数。由[同一参数选择](resolve.md#有号条件)，若 $\chi_L\lesssim L^{1-\eta}$，则 $\alpha=L^{-1+\eta/2}$ 时 $(Z_L)_+$ 有任意严格小于面积的幂上界就够。尚未证明这份有号控制。

## 先算散度和旋度

由[标量原函数](resolve.md#预解式的费用)有
$$
       h_R=\nabla f_R,\qquad
                   \delta_{p_R}h_R=\sum_i Y_i-\Delta_R .
$$
用 $l=\nabla\log(q/p)$。对于给定 $R$ 的函数取尖括号时，坐标微分会多出同 $S_R$ 的乘积均值，这是因为 $\nabla\log(p_R/p)=S_R$。用散度的弱形式则 $\delta_p H=\langle\delta_{p_R}h_R\rangle$。故
$$
    \begin{aligned}
        \delta_q H&=\sum_iY_i-\langle\Delta_R\rangle-l\cdot H,\\
        \partial_j H_i-\partial_i H_j&=\Gamma_{ij}-\Gamma_{ji},\\
        \nabla\langle\Delta_R\rangle&=\alpha H+\langle\Delta_R S_R\rangle .
    \end{aligned}
$$
这些公式只对报告取导数，没有对 $R$ 求导。按[散度和旋度的双线性分部](green.md#一个实向量场的比较)，
$$
 \begin{aligned}
   \mathbb E_*\|u\|_1
       ={}&\mathbb E_* H\cdot (Q_q+\alpha)u
          +\mathbb E_*[u\cdot\langle\Delta_R S_R\rangle]
          +\mathbb E_*[(l\cdot H)\delta_q u]\\
       &-\mathbb E_*\sum_{ij}(\Gamma_{ij}-\Gamma_{ji})\partial_j u_i .
 \end{aligned}
$$
第一项按二次型的配对读。因为 $H$ 逐元非负，[分量比较](resolve.md#分量比较)将该项上控为
$$
       \alpha\mathbb E_*[|H|\, |v|]+
       \mathbb E_*\sum_{ij}
              H_i C_{ij}(\varepsilon_i b_j-u_j)+O(L^{-20}).
$$
用 $C=\langle C_R\rangle+P$ 并去掉非正项，就给 (1) 的第一项。

## 误差

逐 $R$ 用[常向量预解式的矩估计](resolve.md#预解式的费用)，其对数 Hessian 范数至多 $C L^2$。于是恢复所有平均后，
$$
       \mathbb E_*|H|^2\le A\chi_L/\alpha,\qquad
                     \|H\|_{4,*}\lesssim L^8 .
$$
因为好组的重心至多为 $p$，第二条只需全体真实样本的四次矩。相同二次型界还给出 $H$ 的一阶弱导数在组平均下平方可积；按尖括号微分只多出 $\Gamma$，由 $|S_R|\lesssim L$ 即可。因而上文的分部可先用紧支截断及磨光，再由 Cauchy 回到原式。这里 $\alpha\in[L^{-1},1]$，预解式可先按给定 $R$ 的紧支测试表求出可测版本。

第一处 $C'=I+\nabla^2\log q$ 改回 $C$ 时，正如[原公式](resolve.md#分量比较)，用 $\|H\|_{4,*}$、$\|b\|_{2,*}$ 和 $\|C'-C\|_{4,*}$ 的乘积，最后一项可取算子范数的四阶均值开四次方，至多 $C L^{-35}$。再由[光滑分组](smooth.md#结论)，$\|l\|_{4,*}\lesssim L^{-35}$，这是按 $|Y|\le C_1 L$ 时 $|l|\lesssim L^5$ 的逐点上界与二次界插值，球外用高斯尾。又由 $\alpha$ 的预解式、对数 Hessian 上界及 $u$ 逐坐标取绝对值，
$$
         \|\delta_q u\|_{2,*}\lesssim L^6.
$$
故含 $l$ 的项同样为 $O(L^{-20})$。最后按[原一次矩估计](resolve.md#分量比较)将 $\mathbb E_*\|u\|_1$ 换回 $\mathbb E_*|v|^2$，即得 (2)。
