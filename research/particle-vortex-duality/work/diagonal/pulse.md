# 任意荷和实磁倾斜下的局部标量与磁通协方差

**研究推导，待复核。** 采用[幂次余量](shrink.md#结论和量词)及[一枚主圈的实背景估计](pinch.md#结论)。进一步缩小固定 $\epsilon_0>0$ 后，令
$$
    \sigma_x=\nu_x+(8\kappa+1)G_*g^2\ge g^{2+\epsilon_0},
                \qquad c=g^2/(4\pi^2),\qquad \lambda=\kappa g^2 .
$$
允许各站任意不同。取 $\eta=g^{\epsilon_0}$，$m=\sigma-\eta g^2$。本页 $P$ 为无限格横向投影，$C_\eta$ 表示至多 $C\eta^{-C'}$，常数可因行改变。$q$ 是任意有限中性整数荷表，$B\in\ell^2$ 是任意实无散源。各参数给定后先取热力学极限。

## 结论

记 $u=v_q+B$，用[带荷实倾斜律](spread.md#协方差和高斯性)给定期望 $E$。令
$$
          \bar X=E X,\qquad J(B)=-\log H_m(q;B).
$$
$\bar X\in\ell^2$，散度为 $q$。任意此类实背景 $v$ 上，$G_{v,\sigma}$ 是[带单位电荷的协变逆核](dose.md#有质量自由复标量)，联络绕格面的角为 $2\pi v$ 模 $2\pi$。这样的联络可在全格沿坐标累加，因每个胞的散度为整数，平坦差是站相位。$\mathcal D_\sigma[v]$ 是[闭路行列式](magnitude.md#结论)。其二阶导在无散实 $\ell^2$ 上取，延零到正交补。

有 $\delta>0$，与 $\epsilon_0$ 可同时选择，保持 $\delta>\epsilon_0$，使
$$
 \boxed{\begin{aligned}
       \sup_x|E\rho_x^2-G_{\bar X,\sigma}(x,x)|
                                         &\le C g^{1+\delta},\\
       \|J''(B)-\mathcal D_\sigma''[\bar X]\|
                                         &\le C g^{-1+\delta},\\
       \left\|\frac{\operatorname{Cov}X}{c}
                  -P+c\,\mathcal D_\sigma''[\bar X]\right\|
                                         &\le C g^{1+\delta}.
 \end{aligned}}                                                       \tag{1}
$$
所有常数与 $q,B$ 的大小和 $m$ 的上界无关。这里比较的是**在真实平均磁通处**求的自由 Hessian。在原格真空 $q=B=0$，$\bar X=0$。对任意 $0<\mu\le1$，若 $\sigma\ge\gamma\mu^2$，另有
$$
         \|\mathcal D_\sigma''[v]\|\le C_\gamma/\mu .                \tag{2}
$$
这由逐路二次型去掉余弦再用[闭路面积估计](../gauge/coulomb.md#闭游走的充分条件)即得，具体为 $\sum_l C l^{-1/2} e^{-c_\gamma \mu^2 l}$。先对有限支撑旋度取实方向，再由稠密延拓。固定层的 $\ell^2$ 连续性和逐路求导可由绝对面积卷积上界 $\|S_\gamma\|_1^2=O(l^4)$ 及正质量折扣得到。不同整数填面在真实背景的相位相同，在无散方向的实导数也相同。

## 移位后的辅助积分

用[规范高斯分解](alloy.md#分出有限程协方差)的 $C,A=I-R_{\rm b} C R_{\rm b}^*$，$R_{\rm b}=*d$。先在环面 $P_n$ 的像中以
$$
      \frac1{2c}\|\widetilde Z\|^2+V_n(Y+u),
                    \qquad Y=A^{1/2}\widetilde Z
$$
为作用，辅助期望记作 $\langle\,\cdot\,\rangle_u$。实移位在送体积时取任意 $\ell^2$ 逼近。记
$$
       \mathcal K=C_\eta g^{-1-2\omega},\qquad
       D_u=\langle V_n'(Y+u)\rangle_u,\qquad
                      \bar Y=\langle Y\rangle_u .
$$
由[实作用行和 (8)](shrink.md#不动点和选数顺序)，$\|V_n''\|\le\mathcal K$，$\|D_u\|_\infty\le C_\eta$。积分分部及二次求导给
$$
   \bar Y=-c A P_n D_u,\qquad
   J''=\lim_n
       P_n\left[\langle V_n''(Y+u)\rangle_u
                      -\operatorname{Cov}_u(V_n'(Y+u))\right]P_n . \tag{3}
$$
后一式先在固定方向的二次型上读，力协方差的算子范数至多 $2c\mathcal K^2$，因强凸下界 $1/(2c)$。以下 $D_u,\bar Y$ 也记相应无限格读数，则
$$
                 \bar X-u=-c J'(B)=-c P D_u,\qquad
                      \bar Y=A(\bar X-u).                          \tag{4}
$$
真实局部模平方均值为
$$
                     E\rho_x^2=\lim_n
                     \langle u_x^n(Y+u,m)\rangle_u .               \tag{5}
$$

说明过渡。在[实移位的配分公式 (2)](magnitude.md#先移剩余实面)中，(3) 的括号正是有限辅助积分的对数负二阶导数。其范数至多 $\mathcal K+2c\mathcal K^2$，一阶导在零为零，故 $\|D_u\|_2\le(\mathcal K+2c\mathcal K^2)\|u\|_2$。固定层下对有限支撑移位可用[局部实读数和倾斜的收敛](torque.md#剩余曲率的倾斜)，力和各 Hessian 元可由有界局部函数逼近，含其任意两个有限方向的乘积。一般移位由该处的 $\ell^2$ 截断及有界指数矩延伸，力与 Hessian 逐元在移位下有共同 Lipschitz 界，常数可依赖 $g$。投影 $P_n$ 作用于固定方向时在二范数趋于 $P$，由离散 Fourier 或[投影核的局部极限](dynamics.md#投影及加权估计)即得。因此各一、二阶导数的有限方向极限是沿源连续的表达式，在线段上积分即给真实导数。由[协方差恒等式 (2)](spread.md#协方差和高斯性)及其实一阶式得到 (4)，而 (3) 中的 $\bar Y$ 逐分量收敛。相关投影的谐和常数项在固定 $\ell^2$ 移位下消失，先以有限支撑验证即可。

(5) 在局部实源时用同一有限程分解，给定剩余圆周键后的插入恰为真实条件均值，由[不动点的有界逼近](shrink.md#不动点和选数顺序)换为 $u_x^n$。零调和与任意调和周期的替换按[实际联合律](medium.md#真实联合律)及前述实移位证明，因该插入有共同的定层值界与一阶行和。一般 $B$ 仍按 $\ell^2$ 截断，左端可用局部模长矩和实磁源的高斯上界。至此固定层的逼近只用于确认恒等式，以下全部误差由算子范数或逐元共同界给出。

## 高斯替换和均值位置

在 (3) 的 Hessian 项和 (5) 中均用[单圈逼近 (2)](pinch.md#结论)。在 (3) 中先沿 $m+t\mathbf1$ 积 $t\ge0$，按逐根行和转为逐面行和的[求和顺序](canopy.md#曲率导数和局部性)，替换损失至多
$$
          C_\eta g^d\int_0^\infty M_2(t)\,dt
                         \le C_\eta g^{-1+d-2\omega}.              \tag{6}
$$
注意这里 $Y$ 取原来 $m$ 的辅助积分，只有不动点读数的第二变量加 $t$。根均值替换损失为 $C_\eta g^{1+d/3}$。保留圈段的权有[任意固定阶模界 (7)](pinch.md#去掉原相位后的模估计)，故在给定 $g$ 后可以先限制长度、空间和方向，再过无限体积。具体对每个长度的逐面行和，固定步列后对根平移求和只需填面绝对面积的平方，时间积分把 $s_0$ 换成 $s_0/T$，长度尾按该处指数界可和。有限长度的截断先在任意固定有限方向上取极限，再用同一行和延拓。

对任一保留闭圈，令 $j=R_{\rm b}^*S_\gamma$，$w=P_n A^{1/2} S_\gamma$。则
$$
 \left|\left\langle e^{i\Phi_\gamma(Y)}\right\rangle_u
           -e^{i\Phi_\gamma(\bar Y)}e^{-g^2\|w\|^2/2}\right|
       \le C c\mathcal K\,\min(1,g^2\|w\|^2).                      \tag{7}
$$
将[一维特征函数的分部积分](marked.md#去掉随机预解式)用于任一单位方向上的中心化读数，方程 $\varphi'(s)+s\varphi(s)$ 的右侧是 $\sqrt c$ 乘中心化力与相位的配对再乘模一常数。按 (3) 的力方差界，其模至多 $C c\mathcal K$。将相位减一并用中心化读数的二阶矩，还可乘 $C|s|$，积分到 $s=g\|w\|$ 得 (7)。任意倾斜下都先减掉均值，故无需反号对称。送体积后
$$
        \|w\|^2=(j,Gj)-(j,Cj)
$$
如[恢复磁高斯](sole.md#剩余磁高斯)，$G$ 为普通格 Laplace 逆。与 (1) 所引主圈中的磁因子相乘，恰好恢复 $e^{-g^2(j,Gj)/2}$。

此时的确定相位是 $\Phi_\gamma(u+\bar Y)$。按 (4)，
$$
            \bar X-u-\bar Y=(I-A)(\bar X-u)
                          =-c R_{\rm b} C R_{\rm b}^* D_u .
$$
因此用 $\bar X$ 代替 $u+\bar Y$ 只需加一份实键势
$k=-2\pi c C R_{\rm b}^* D_u$。
它满足 $\|k\|_\infty\le C_\eta g^2$，并且余微分为零，因为 $C$ 是三个方向相同的格卷积。于是对任意根、任一固定有限阶 $p$，
$$
            \left\|\oint_\gamma k\right\|_{p,\,S_l=x}
                                   \le C_{\eta,p}g^2\sqrt l .       \tag{8}
$$
确实在自由游走下一步条件均值为零，增量有共同上界。分别对前半和逆向后半用鞅矩界及有界半桥密度即可。该步保留了真实均值位置，不需 $\|u\|_2$ 或 $\|\bar X\|_2$ 的一致上界。

## 逐个长度合并

写 $\mathfrak a=\sum_e |S_\gamma(e)|$。以 $l$ 步闭桥为概率，真实时间仍独立，(7)、(8) 和[两份自能的估计 (4)](sole.md#一份带速率的闭桥平均)依次给误差因子
$$
           C_\eta\left[g^{1-2\omega}g^2 l
                   +g^2\sqrt l + g^2 l^{1-1/120}\right]
                     =: C_\eta E_l .                             \tag{9}
$$
解释这里其余权及范数。第一项用 $\|w\|^2\le(j,Gj)$ 及[闭桥电流矩](walk.md#结论)，乘上原来的 $W_* e^{-g^2(j,Cj)/2}$。第二项改用 $G$ 的磁指数。第三项将
$W_*(L,0)e^{-g^2(j,Gj)/2}$
换成 $e^{-\eta g^2 T}$，用 $|e^x-e^y|\le |x-y|(e^x+e^y)$，$|x-y|$ 的二阶矩开根至多 $C g^2 l^{1-1/120}$。三次误差都乘 $e^{-(m,L)}\le1$。各正权按[未去绝对值的模界 (7)](pinch.md#去掉原相位后的模估计)取固定高阶矩，合并后另付 $C l^\omega e^{-c'\eta g^2 l}$。根插入 $s_0$ 的各固定阶矩有界，积分质量方向后的 $s_0/T$ 有相应 $C/l$ 界。取足够大的固定阶，Hölder 可同时保留这些因子及 $\mathfrak a^2$ 的 $C l^2\log^2(2+l)$ 界。

对 (8) 在逐面 Hessian 行和中还需说明先固定根的次序。其它各项的路径上界与根位置无关，先对固定步列平移后，两个偏导的绝对系数总和至多 $C\mathfrak a^2$。(8) 的势可以破坏平移性。给每个根的环量取足够大固定阶矩，剩下的因子在根位置上共有 $O(l^3)$ 个可能非零。对这些位置用[逐个标号求和](vein.md#带有限指标的行和)末段的 Hölder 不等式，代价可取 $C_\omega l^\omega$，余下为各绝对系数之和与权的共同矩。此处只须 (8) 自身阶数充分大，因为其它因子全部留下与根平移无关的上界。由此两类读数的总误差分别至多
$$
 \begin{aligned}
     &C_\eta\sum_l l^{-3/2+2\omega}e^{-c'\eta g^2 l} E_l
                             \le C_\eta g^{1+1/60-6\omega},\\
     &C_\eta\sum_l l^{-1/2+2\omega}\log^2(2+l)
                                     e^{-c'\eta g^2 l} E_l
                             \le C_\eta g^{-1+1/60-8\omega}.
 \end{aligned}                                                       \tag{10}
$$
上界用了 $\omega$ 可按 $d$ 固定取得充分小。

最后按[时间和根循环移位](array.md#一阶精度的高斯替换)，恢复的权是 $e^{-(\sigma,L)}$。根均值有无步项和有步的 $s_0$，给 $G_{\bar X,\sigma}(x,x)$。Hessian 中对无散方向微分与根位置无关，环量只读实际背景 $\bar X$，故 $s_0/T$ 可在整圈循环平均成 $1/l$，得到 $\mathcal D_\sigma''[\bar X]$。若先取有限支撑方向，所有长度和可用上述绝对行和，随后再取二范数极限。结合 (3)、(6)、(10) 即得 (1)，因为 $c\mathcal K^2\le C_\eta g^{-4\omega}$。例如先取 $\delta=d/10$，再缩小 $\epsilon_0$ 吸收全部多项式损失。

这也给任意实再倾斜下的共同中心高斯极限，误差可用
$\|\operatorname{Cov}X/c-P\|\le C g^2/\sqrt{\inf\sigma}+C g^{1+\delta}$
于 $\inf\sigma\le1$，更高质量把分母换成一。沿实源积分再用[复系数的正常族](spread.md#协方差和高斯性)即可。若需 $\sigma\ge\gamma\mu^2$ 下 $J''\le C/\mu$ 在 $\mu$ 较大的部分也一致，可用[未耦合闭路比较](spread.md#从一侧限制自由能的曲率)处理 $\mu>C_1 g$，其余直接用 (1)–(2)。
