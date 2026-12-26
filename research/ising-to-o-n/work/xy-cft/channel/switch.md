# 改换整批真实局部系数与任意重叠的磁窗

**条件定理，研究推导待复核。** 采用[小接线给出的参数范围](window.md)的模型、标准柱曲率前提、局部实作用 $S,S'$ 及参数
$$
              \tfrac32-\gamma=p_*<p<1,\qquad
              w\le T n^{-p},\qquad m\asymp n^{p-\eta}.
$$
$\eta>0$ 足够小，$m$ 取二幂。两张表均支在 $Q_{Bn}$ 的中心上，对确定位置集 $A$，在 $\operatorname{dist}_\infty(x,A)\le C_0m$ 的中心上相同。$C_0$ 只须取固定大常数。记 $\mu_S=e^S\mu/Ee^S$，$\mu$ 为原全格。实磁窗
$$
             M=(n^3 X_n)^{-1/2}\sum_x f_x\cdot s_x,\qquad |f_x|\le B
$$
支撑有限，允许与两份系数表及 $A$ 任意重叠。则对某个 $\sigma>0$，
$$
 \boxed{\begin{aligned}
    \left\|\frac{d(\mu_{S'})_A}{d(\mu_S)_A}-1\right\|_{L^q(\mu_S)}
                         &\le C_q n^{-\sigma}
                                       &&(1\le q<\infty),\\
    \sup_{|H(s_A)|\le1}\big|E_{\mu_{S'}}H e^{\mathrm iM}
                         -E_{\mu_S}H e^{\mathrm iM}\big|
                         &\le C n^{-\sigma}.
 \end{aligned}}                                                      \tag{1}
$$
第一式对调两表也成立，因而两种方向的相对熵至多 $C n^{-2\sigma}$。$A=\varnothing$ 时，第二式特别给较强无迹改强图和原图中同一磁窗的特征函数比较。这里没有给额外报告条件下最坏角型的逐点比较。

## 同一色的一次替换

先令两套表只在同一色的一批格中不同，分色和各格核心 $C_i$ 沿用[固定次分色](update.md#一次分色)。给定这些核心以外的全部角 $\mathcal E$ 后，各核心相互独立。$C_0$ 充分大时 $A$ 不碰这些核心。以 $S_i^0,S_i^1$ 表两张表在相应放宽格 $B_i$ 内中心的作用。记 $L_i^*=L(S_i^1,S_i^0)$ 为[单格比值](cell.md#幂次误差)，按当前 $\mathcal E$ 读取。投影到 $\mathcal E$ 上的密度比为
$$
       \frac{\prod_i L_i^*}{E_{\mu_S}\prod_i L_i^*}.
$$
其中每格的确定补偿已在总分母中消去。以下不对 $\prod L_i^*$ 的未归一均值作小量假设。

从原全格先生成 $S$ 的[未加权终局](update.md)，记过程为 $Q$。按[局部均值和涨落 (1)](tolerance.md#一格上的比较)及其任意阶段的推论，在此终局记录上、以及对应的充分大自由初值上，
$$
             \|\log L_i^*\|_q\le C_q A_m,\qquad
                 E e^{q|\log L_i^*|}\le C_q .
$$
令 $W=\sum_i(\log L_i^*-E_Q\log L_i^*)$。用[偶格表 (1)](array.md#偶部的指数矩)及[尺度选择 (3)](window.md#两种格表的尺度选择)，有 $\|e^W-1\|_{L^{2q}(Q)}\le C_q n^{-\sigma}$。由[整份乘积 (2)](window.md)，$\mu_S$ 是 $Q$ 在路径上乘一份二阶有界的归一权后的终局，故
$$
               \|e^W-1\|_{L^q(\mu_S)}\le C_q n^{-\sigma}.
$$
归一后即得 (1) 第一式，先在 $\mathcal E$ 上成立，再以条件 Jensen 收到 $A$。

## 乘积中的一次磁项保持符号

将 $M$ 限制到每个更新核心，改用该格 $m$ 的磁单位，参数记作 $t_i$，含虚数单位。令 $l=\lceil n/m\rceil$，则
$$
                    |t_i|\le C(m/n)^{3/2}\sqrt{X_m/X_n}
                                      \le C' l^{-3/2}.
$$
在给定 $\mathcal E$ 后，核心部分的条件特征函数按格相乘，记前后两份因子为 $b_i^0,b_i^1$，模均至多一。由第一式，将外部角律统一成 $(\mu_S)_{\mathcal E}$ 只付 $O(n^{-\sigma})$。令 $d_i=b_i^1-b_i^0$，则逐张表有
$$
    \left|\prod_i b_i^1-\prod_i b_i^0\right|
              \le \left|\sum_i d_i\right|
                 +\sum_i |d_i|\big(|1-b_i^0|+|1-b_i^1|\big).
                                                                    \tag{2}
$$
确实对 $b_i(s)=(1-s)b_i^0+s b_i^1$ 的乘积求导。将各个 $d_i$ 所乘的少一项乘积换成完整乘积，代价至多 $|d_i||1-b_i(s)|$，对 $0\le s\le1$ 积分。

在未加权终局的角表上，[一次磁导数 (1)](tolerance.md#一格上的比较)给
$$
     d_i=t_i a_i+R_i,\quad
    \|a_i\|_q\le C_q B_m,\qquad
    \|R_i\|_q\le C_q\lambda |t_i|^2,\qquad
     \|1-b_i^j\|_q\le C_q|t_i|.
$$
其中 $a_i$ 半周奇，$\lambda=C_T n^{-\eta}$。上述每个范数界亦在分离后的大自由初值中成立。由[奇格表的二阶和 (3)](array.md#奇部的二阶矩)，
$$
      \big\|\sum_i t_i a_i\big\|_{L^2(Q)}
         \le C l^{3-\gamma-3/2} B_m = C l^{p_*} B_m .
$$
余项和及 (2) 第二项的 $L^2(Q)$ 范数至多 $C(\lambda+B_m)$，只需 Hölder、三角不等式及 $\sum |t_i|^2\le C$。按[奇偶两种单位 (3)](window.md#两种格表的尺度选择)，这给 (2) 左端的二阶幂小量。再次乘回 $Q$ 的归一权，即给 $\mu_S$ 下一阶幂小量。条件特征函数中来自 $M$ 其余部分的因子模一，所以可同时保留 $H$。得 (1) 第二式，必要时减小 $\sigma$。

## 合并各色

按固定的色数分批改变，所有中间表保持同一参数界。特征函数一式直接用三角不等式。对密度，若 $P_0,P_1,P_2$ 为连续三份边缘，令 $L_{ij}=dP_j/dP_i$。则
$$
   E_{P_0}|L_{02}-L_{01}|^q
            = E_{P_1} L_{01}^{q-1}|L_{12}-1|^q
            \le (E_{P_0}L_{01}^{2q-1})^{1/2}
                         (E_{P_1}|L_{12}-1|^{2q})^{1/2}.
$$
从所需的次数倒推只用固定有限多个阶数。这证明第一式。相对熵由密度比减一的二阶矩上界得到。
