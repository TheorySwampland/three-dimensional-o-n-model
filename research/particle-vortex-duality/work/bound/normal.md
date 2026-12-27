# 一条空间闭线附近的长度标定

**几何定理，研究推导待复核。** 本页是[单窗远尾](filament.md)的确定性部分。给定 $\mu>0$。$\gamma$ 是三维一条有向光滑嵌入闭线，参数 $s\in\mathbb R/l\mathbb Z$ 为弧长。取光滑紧支实一形式 $F_0$，某 $a>0$ 使
$$
        F_0(\gamma(s))=a\,\dot\gamma(s)^\flat,\qquad
        a-|F_0(x)|\ge c\min\big\{1,\operatorname{dist}(x,\gamma)^2\big\}.
                                                                    \tag{1}
$$
$\flat$ 表欧氏度量给出的对偶。这样的表可以在法管内用切向的平行复制乘上关于法距平方的光滑截断得到，截断在零处为一且导数严格负。令 $F$ 为 (1) 的一个充分小的光滑扰动。只须在固定细管内 $C^3$ 充分接近，管外上确界保有固定严格余量，不要求管外导数有界于预定常数。

存在 $\alpha$ 近 $\mu/a$，以及 $\lambda$ 在含 $\alpha$ 的固定小区间上的一族闭线 $\gamma_\lambda$，为原线的 $C^2$ 近邻。令
$$
         v(\lambda)=\int_{\gamma_\lambda}F,\qquad
     H(\lambda)=\mu\operatorname{length}(\gamma_\lambda)-\lambda v(\lambda).
$$
则
$$
 \boxed{\qquad
      H(\alpha)=0,\quad H'(\lambda)=-v(\lambda)<0,\quad
          v'(\lambda)>0,\qquad
     d(F)=\inf_{\phi\in C_c^\infty}\|F+\nabla\phi\|_\infty=\mu/\alpha .
       \qquad}                                                       \tag{2}
$$
未扰动时 $\alpha=\mu/a,\ \gamma_\alpha=\gamma$。以下给出比单条线更强的标定。

用 $\mathcal I$ 表[有限总长的整数闭流](skeleton.md)。对 $N\in\mathcal I$ 置
$$
                         D(N)=\mu\|N\|_{\rm TV}-\alpha N(F).
$$
有常数 $\epsilon_*>0$，使 $0\le D(N)<\epsilon_*$ 时可给同一个 $N$ 取一个整数 $j$，在整个上述 $\lambda$ 小区间都有
$$
 \boxed{\qquad
       |j|\le C\|N\|_{\rm TV},\qquad
             \mu\|N\|_{\rm TV}-\lambda N(F)\ge j H(\lambda) .
       \qquad}                                                       \tag{3}
$$
在某一 $\lambda$ 取等，必有 $j\ge0$ 且 $N=j[\gamma_\lambda]$。每个这样的整数重数都达到对应的等式，使用标定时不必预先假设 $D(j[\gamma_\lambda])$ 小。所有余量及导数界可在所指邻域内一致选取。

## 法管中的驻线

取光滑周期正交法架，写
$$
                      x=\Psi(s,y)=\gamma(s)+N_1(s)y_1+N_2(s)y_2 .
$$
可先沿曲线平行移动法架，再用与 $s$ 成正比的转角消去绕行后的角差。取足够小的嵌入管。对图形 $y=y(s)$，令
$$
    L_\lambda(s,y,p)=\mu|W|-\lambda F(\Psi(s,y))\cdot W,\qquad
         W=\partial_s\Psi(s,y)+\partial_y\Psi(s,y)p .
$$
先用 $F_0,\ \lambda_0=\mu/a$。$L_{\lambda_0}\ge0$，在 $y=p=0$ 为零，其关于 $(y,p)$ 的 Hessian 一致正定。确实 (1) 给 $c|y|^2$ 下界，$y=0$ 时 $p$ 的二次项为 $\mu |p|^2/2$。半正定 Hessian 的核先须有 $y$ 分量为零，此后 $p$ 也为零。

方程
$$
               L_y-\frac{d}{ds}L_p=0                                \tag{4}
$$
在此解线性化后的周期算子 $\mathcal L$ 的二次型故至少 $c\int(|w|^2+|w'|^2)$。它在周期 $C^2$ 到 $C^0$ 间有有界逆。确实首项系数可逆，周期齐次解由能量式为零，写二阶方程为一阶系统，选周期初值只需解可逆的有限维线性方程，常数变易给所需范数界。因此由隐函数定理，对上述扰动及 $\lambda$ 近 $\lambda_0$ 有唯一邻近周期解 $y_\lambda$，给出 $\gamma_\lambda$。系数光滑时由方程解出 $y''$ 逐阶得到光滑性。关于 $\lambda$ 至少二阶连续可微，界由固定法管内的 $C^3$ 数据给出。

微分 $H$，轨道变化项由 (4) 消去，只余 $-v$。令 $V(y)$ 为 $F$ 在相应法图上的环量，在未扰动图的零解处有 $V(0)=al$，且
$$
               V'(0)[w]=-a\int\gamma''(s)\cdot
                                 \big(N_1 w_1+N_2 w_2\big)\,ds .
$$
这是驻线方程将环量微分换为 $a$ 倍长度微分。闭线不可能处处曲率为零，故此泛函非零。微分 (4) 得 $\mathcal L\,\partial_\lambda y=V'(0)$，右端用积分密度表示，于是
$$
                v'(\lambda_0)
                  =\langle\partial_\lambda y,\mathcal L\,\partial_\lambda y\rangle>0 .
$$
缩小邻域便有 (2) 中的严格微分符号，并有唯一零点 $\alpha$。

## 逐向量的闭一形式

记
$$
            P_\lambda(s)=L_p(s,y_\lambda,y'_\lambda),\qquad
            b_\lambda(s)=L_\lambda(s,y_\lambda,y'_\lambda).
$$
取周期函数 $\chi_\lambda$，零均值且
$\chi_\lambda'=b_\lambda-H(\lambda)/l$。设
$$
            \psi_\lambda(s,y)=\chi_\lambda(s)
                             +P_\lambda(s)\cdot(y-y_\lambda(s)).
$$
对沿 $s$ 正向的图切向量 $(1,p)$，
$$
 \begin{aligned}
    d\psi_\lambda(1,p)+H(\lambda)/l
       =b_\lambda+P'_\lambda\cdot(y-y_\lambda)
                            +P_\lambda\cdot(p-y'_\lambda).
 \end{aligned}
$$
右端正是 $L_\lambda$ 关于 $(y,p)$ 在驻图上的切平面，因为 (4) 给 $P'_\lambda=L_y$。故在小邻域内由统一严格凸性得
$$
   \mu|w|-\lambda F(w)
        \ \ge\ d\psi_\lambda(w)+(H(\lambda)/l)\,ds(w).              \tag{5}
$$
这里 $w$ 取物理向量，$ds$ 是管内周期坐标微分。由齐次性先对邻近正切方向成立，等号只在驻图上正切向。对其余单位方向，在原来的中心线及基参数处有固定严格余量，$\psi_{\lambda_0}=0$。故先定足够细的固定管，再缩小参数邻域，得到管内全部向量的 (5)。这一步只要管外的修改不进入所用管即可。

用固定径向切口延拓 $\psi_\lambda$ 为全空间紧支光滑函数，在内管 $U_2$ 保留原值，另取 $U_1\Subset U_2$ 为较细的管，二者均含全部 $\gamma_\lambda$。在原参数时 $\psi=0$，故扰动后延拓的 $C^1$ 范数可一致充分小。利用 (1) 管外的严格余量，得到 $U_1$ 以外
$$
               \mu|w|-\lambda F(w)-d\psi_\lambda(w)
                                                 \ge c_1 |w| .      \tag{6}
$$
在 $\lambda=\alpha$，(5) 右边只留精确微分，结合 (6) 给 $d(F)\le\mu/\alpha$，沿 $\gamma_\alpha$ 的闭线积分给反向。于是 (2) 成立，对所有 $N$ 有 $D(N)\ge0$。

## 回路只付同一个整数

取 $N$ 的[保总变差的闭线表示](skeleton.md#以总长度为序的紧性)。沿每个闭路积分 (5)–(6) 在 $\lambda=\alpha$ 的结论，(6) 给 $U_1$ 以外的总长度至多 $D(N)/c_1$。取 $\epsilon_*<c_1\operatorname{dist}(U_1,U_2^c)$，则每条闭路只要遇到 $U_1$ 就必全部在 $U_2$ 内。对这些路按 (5) 得费用下盖 $j H(\lambda)$，其中 $j$ 是 $\int ds/l$ 的总和，为整数，且其绝对值至多 $C\|N\|_{\rm TV}$。其余闭路按 (6) 付严格正费用，除非长度为零。$j$ 的选取不涉及 $\lambda$，所以 (3) 对同一批路同时成立。若等号成立，所有非零速度都须处在 $\gamma_\lambda$ 的正切方向，按弧长参数即为若干整次正绕行。反过来对 $\gamma_\lambda$ 自身 (5) 逐点取等，故任意非负整数重数均达到等式。
